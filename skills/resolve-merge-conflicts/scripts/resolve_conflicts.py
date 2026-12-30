#!/usr/bin/env python3
"""Inspect and resolve explicitly selected Git conflict files."""
import argparse
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import tempfile
import sys


class ConflictError(ValueError):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ConflictError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def marker(line):
    # Recognize marker-like lines even when their labels are malformed.
    match = re.match(r"^(<{7}|={7}|>{7}|[|]{7})(.*)$", line.rstrip("\r\n"))
    if not match:
        return None
    kind, tail = match.groups()
    if tail and not tail[0].isspace():
        raise ConflictError("malformed marker")
    if kind == "=======" and tail.strip():
        raise ConflictError("separator has a label")
    return kind


def parse(text):
    """Return original lines and (start, ancestor, separator, end) indices."""
    if re.search(r'\r(?!\n)', text):
        raise ConflictError('bare CR line endings are unsupported')
    lines = re.findall(r'[^\n]*\n|[^\n]+\Z', text)
    blocks = []
    start = ancestor = separator = None
    for i, line in enumerate(lines):
        kind = marker(line)
        if kind is None:
            continue
        if kind == "<<<<<<<" and start is None:
            start = i
        elif kind == "|||||||" and start is not None and ancestor is None and separator is None:
            ancestor = i
        elif kind == "=======" and start is not None and separator is None:
            separator = i
        elif kind == ">>>>>>>" and start is not None and separator is not None:
            blocks.append((start, ancestor, separator, i))
            start = ancestor = separator = None
        else:
            raise ConflictError(f"unexpected or nested marker at line {i + 1}")
    if start is not None:
        raise ConflictError(f"unterminated block at line {start + 1}")
    return lines, blocks


def resolve(text, choices):
    lines, blocks = parse(text)
    if isinstance(choices, str):
        choices = [choices] * len(blocks)
    if not isinstance(choices, list) or len(choices) != len(blocks):
        raise ConflictError("provide one choice per block")
    if any(c not in ("head", "theirs", "both", "none") for c in choices):
        raise ConflictError("unknown side")
    result, pos = [], 0
    for (start, ancestor, sep, end), choice in zip(blocks, choices):
        result.extend(lines[pos:start])
        ours = lines[start + 1:ancestor if ancestor is not None else sep]
        theirs = lines[sep + 1:end]
        if choice == "head":
            result.extend(ours)
        elif choice == "theirs":
            result.extend(theirs)
        elif choice == "both":
            result.extend(ours)
            if ours and theirs:
                result.append("\r\n" if lines[start].endswith("\r\n") else "\n")
            result.extend(theirs)
        pos = end + 1
    result.extend(lines[pos:])
    output = "".join(result)
    if parse(output)[1]:
        raise ConflictError("output still contains conflicts")
    return output


def safe_path(root, name):
    # Require Git-style paths and reject links/junctions at every component.
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ConflictError("expected a repository-relative slash path")
    parts = name.split("/")
    if any(p in ("", ".", "..") or p.lower() == ".git" for p in parts):
        raise ConflictError(f"invalid path: {name}")
    path = root
    for part in parts:
        path = path / part
        info = path.lstat()
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 0x400:
            raise ConflictError(f"link or reparse point: {name}")
    if not stat.S_ISREG(info.st_mode):
        raise ConflictError(f"not a regular file: {name}")
    if not path.resolve().is_relative_to(root):
        raise ConflictError(f"path escapes repository: {name}")
    return path


def git_files(root):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    top = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", str(root), "rev-parse", "--show-toplevel"],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, check=True)
    if Path(os.fsdecode(top.stdout.rstrip(b"\r\n"))).resolve() != root:
        raise ConflictError("--repo must be the Git worktree root")
    result = subprocess.run(
        ["git", "-c", "core.fsmonitor=false", "-C", str(root), "diff", "--no-ext-diff", "--no-textconv", "--name-only", "--diff-filter=U", "-z", "--"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env=env, check=True)
    return [p.decode("utf-8", "strict") for p in result.stdout.split(b"\0") if p]


def read_file(root, name):
    path = safe_path(root, name)
    data = path.read_bytes()
    if b"\0" in data:
        raise ConflictError("binary file")
    return path, data, data.decode("utf-8-sig")


def build_plan(root, names, rules):
    if not isinstance(rules, dict):
        raise ConflictError("rules must be a JSON object")
    if set(rules) - set(names):
        raise ConflictError("rules contain paths outside the selection")
    plan = []
    errors = []
    for name in names:
        try:
            path, data, text = read_file(root, name)
            _, blocks = parse(text)
            if not blocks:
                if name in rules:
                    raise ConflictError("rule supplied for a file without conflicts")
                continue
            if name not in rules:
                raise ConflictError("missing rule")
            output = resolve(text, rules[name]).encode("utf-8")
            if data.startswith(b"\xef\xbb\xbf"):
                output = b"\xef\xbb\xbf" + output
            plan.append((name, path, data, output))
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{name}: {exc}")
    return plan, errors


def plan_token(root, plan):
    entries = [(name, digest(before), digest(after)) for name, _, before, after in plan]
    return digest(json.dumps([str(root), entries], ensure_ascii=True, separators=(",", ":")).encode())


def apply_plan(root, plan):
    # Stage complete files beside their targets, then replace after rechecking.
    # A failure after a replacement can leave earlier files applied.
    for name, _, before, _ in plan:
        path = safe_path(root, name)
        if path.stat().st_nlink != 1 or path.read_bytes() != before:
            raise ConflictError(f"changed or hard-linked file: {name}")
    for name, _, before, after in plan:
        path = safe_path(root, name)
        original = path.stat()
        temp = None
        try:
            with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".conflict-", delete=False) as stream:
                temp = Path(stream.name)
                stream.write(after)
                stream.flush()
                os.fsync(stream.fileno())
            os.chmod(temp, stat.S_IMODE(original.st_mode))
            current_path = safe_path(root, name)
            current = current_path.stat()
            if (not os.path.samestat(original, current) or current.st_nlink != 1
                    or current_path.read_bytes() != before):
                raise ConflictError(f"changed or hard-linked file: {name}")
            os.replace(temp, current_path)
            temp = None
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("inspect", "classify", "plan", "preview", "apply", "verify"))
    parser.add_argument("--repo", default=".", help="repository root")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--from-git", action="store_true")
    group.add_argument("--paths", nargs="+", help="exact repository-relative paths")
    parser.add_argument("--rules", help="JSON file mapping paths to sides or lists of sides")
    parser.add_argument("--approve", help="token printed by preview; required for apply")
    args = parser.parse_args(argv)
    try:
        root = Path(args.repo).resolve(strict=True)
        names = sorted(set(git_files(root) if args.from_git else args.paths))
        if len({os.path.normcase(n) for n in names}) != len(names):
            raise ConflictError("duplicate paths on this platform")
        if args.command in ("inspect", "classify", "verify"):
            failed = False
            for name in names:
                try:
                    _, _, text = read_file(root, name)
                    lines, blocks = parse(text)
                    print(json.dumps({"path": name, "status": ("conflict" if blocks else
                                                 "unmerged-without-markers" if args.from_git else "clean"),
                                      "blocks": [{"start": a + 1, "end": d + 1,
                                                  "diff3": b is not None, "index_unmerged": args.from_git,
                                                   **({"text": "".join(lines[a:d + 1])}
                                                      if args.command == "inspect" else {})}
                                                 for a, b, _, d in blocks]}, ensure_ascii=True))
                    failed |= bool(blocks)
                except (OSError, UnicodeError, ValueError) as exc:
                    print(json.dumps({"path": name, "status": "error", "reason": str(exc)}))
                    failed = True
            return int(failed or bool(args.from_git and names)) if args.command == "verify" else 0
        if not args.rules:
            raise ConflictError("--rules is required")
        rules = json.loads(Path(args.rules).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_object)
        plan, errors = build_plan(root, names, rules)
        if errors:
            for error in errors:
                print(error, file=sys.stderr)
            return 1
        token = plan_token(root, plan)
        if args.command == "apply":
            if not plan:
                raise ConflictError("no conflicts to apply")
            if not args.approve or args.approve != token:
                raise ConflictError("approval missing or stale; preview again")
            apply_plan(root, plan)
            for name, _, _, after in plan:
                _, actual, text = read_file(root, name)
                if actual != after or parse(text)[1]:
                    raise ConflictError(f"verification failed: {name}")
            print(f"Applied and verified {len(plan)} file(s)")
        else:
            for name, _, before, after in plan:
                print(f"{name}: {digest(before)} -> {digest(after)}")
                if args.command == "preview":
                    for line in difflib.unified_diff(before.decode("utf-8").splitlines(keepends=True),
                                                     after.decode("utf-8").splitlines(keepends=True),
                                                     fromfile=name, tofile=name):
                        sys.stdout.write(line)
                        if not line.endswith(("\n", "\r")):
                            sys.stdout.write("\n")
            if args.command == "preview":
                print(f"Approval token: {token}")
        return 0
    except (OSError, UnicodeError, ValueError, subprocess.SubprocessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
