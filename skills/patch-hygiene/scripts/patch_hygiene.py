"""Read-only patch checks. See references/checker.md for the interface."""
import argparse
import ast
import fnmatch
import json
import os
import re
import subprocess
import sys
from pathlib import PurePosixPath

DEFAULTS = {
    "max_files": 40, "max_added": 800, "max_comment_run": 3,
    "comment_density": 0.2, "density_min": 10, "reindent_warn": 10,
    "require_lf": False, "ignore": ["*.lock", "*-lock.json", "*.min.js"],
    "comments": {".cs": "//", ".fs": "//", ".c": "//", ".cpp": "//",
                 ".h": "//", ".java": "//", ".js": "//", ".ts": "//",
                 ".jsx": "//", ".tsx": "//", ".go": "//", ".rs": "//",
                 ".py": "#", ".sh": "#", ".ps1": "#", ".rb": "#"},
}
MARKER = re.compile(r"\b(TODO|FIXME|XXX|HACK)\b")
ISSUE = re.compile(r"(?:#\d+|\b[A-Z][A-Z0-9]+-\d+\b)")
NARRATION = re.compile(r"\b(previously|we used to|now we|was renamed)\b", re.I)
DAMAGE = re.compile(r"тА[ФУШЩЬЭ]|вЂ[\u0459\u045a\u045c\u045d\u2018\u2019\u201c\u201d]|\ufffd{2,}")



def parse(diff):
    """Read unified diff files and hunks, including ordinary ---/+++ headers."""
    path = None
    hunk = None
    old_left = new_left = 0
    files = []
    line = 0
    old_header = file_headers = pending_pair = False
    git_file = binary = recognized = False
    for raw in diff.split("\n"):
        if hunk is not None and (old_left or new_left):
            if raw.startswith("\\ No newline at end of file"):
                continue
            if raw[:1] not in ("+", "-", " "):
                raise ValueError("Incomplete diff hunk")
            kind = raw[0]
            hunk.append((kind, line, raw[1:]))
            if kind != "+":
                old_left -= 1
            if kind != "-":
                new_left -= 1
                line += 1
            if min(old_left, new_left) < 0:
                raise ValueError("Invalid diff hunk length")
            continue
        hunk = None
        if raw.startswith("diff --git "):
            if old_header or pending_pair:
                raise ValueError("Incomplete file headers")
            path = None
            file_headers = False
            git_file = True
            binary = False
        elif binary:
            continue
        elif raw.startswith("--- "):
            if old_header or pending_pair:
                raise ValueError("Incomplete file headers")
            path = None
            old_header = True
        elif raw.startswith("+++ "):
            if not old_header:
                raise ValueError("New file header without old file header")
            value = raw[4:].split("\t", 1)[0].rstrip("\r")
            if value.startswith('"'):
                value = ast.literal_eval(value)
            if value != "/dev/null":
                path = value.removeprefix("b/")
                files.append((path, []))
            old_header = False
            file_headers = pending_pair = True
        elif raw.startswith("@@"):
            match = re.match(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@", raw)
            if not match or old_header:
                raise ValueError("Invalid diff hunk header")
            if not file_headers:
                raise ValueError("Hunk without file headers")
            pending_pair = False
            old_left = int(match.group(2) or 1)
            new_left = int(match.group(4) or 1)
            line = int(match.group(3))
            hunk = []
            if path is not None:
                files[-1][1].append(hunk)
            recognized = True
        elif raw.startswith("\\ No newline at end of file"):
            continue
        elif git_file and raw.startswith(("old mode ", "new mode ", "new file mode ",
                                          "deleted file mode ", "Binary files ",
                                          "similarity index ", "rename from ", "rename to ")):
            recognized = True
        elif git_file and raw == "GIT binary patch":
            recognized = binary = True
        elif git_file and raw.startswith("index "):
            continue
        elif raw.strip():
            raise ValueError("Input is not a unified diff")
    if old_header or pending_pair or (hunk is not None and (old_left or new_left)):
        raise ValueError("Incomplete diff")
    if diff.strip() and not recognized:
        raise ValueError("Input is not a unified diff")
    return files

def code_like(text):
    """Only flag strong syntax signals in comment bodies."""
    s = text.strip()
    if not s or s.endswith(".") or ". " in s:
        return False
    return bool(re.match(r"^(?:return\s+\w+\s*;|(?:var|const|let)\s+\w+\s*=|"
                         r"\w+\s*=\s*[^=].*;|\w+(?:\.\w+)*\([^)]*\)\s*;|"
                         r"def\s+\w+\([^)]*\):)$", s))


def inspect(diff, cfg):
    findings, stats = [], {}

    def add(sev, rule, path, line, message):
        findings.append(dict(sev=sev, rule=rule, file=path, line=line, msg=message))

    files = [(p, h) for p, h in parse(diff)
             if not any(fnmatch.fnmatchcase(p, pat) for pat in cfg["ignore"])]
    total = sum(k == "+" for _, hs in files for h in hs for k, _, _ in h)
    if len(files) > cfg["max_files"] or total > cfg["max_added"]:
        add("WARN", "shape", "-", 0, f"{len(files)} files and {total} added lines exceed budget")
    for path, hunks in files:
        prefix = cfg["comments"].get(PurePosixPath(path).suffix.lower(), "")
        added = comments = longest = churn = 0
        for h in hunks:
            before = [t.strip() for k, _, t in h if k == "-"]
            after = [t.strip() for k, _, t in h if k == "+"]
            if before and after and before == after:
                severity = "WARN" if PurePosixPath(path).suffix.lower() in (".py", ".yml", ".yaml", ".sh", ".ps1", ".fs") else "ERROR"
                add(severity, "whitespace-only", path, h[0][1], "Hunk changes whitespace only; check semantics")
                churn += len(before) + len(after)
            run = 0
            previous = -2
            for kind, line, text in h:
                if kind != "+":
                    run = 0
                    continue
                added += 1
                if text.endswith("\r"):
                    if cfg["require_lf"]:
                        add("ERROR", "crlf", path, line, "CRLF on an LF path")
                    text = text[:-1]
                if text and text != text.rstrip() and PurePosixPath(path).suffix.lower() not in (".md", ".mdx"):
                    add("ERROR", "trailing-space", path, line, "Trailing whitespace")
                if DAMAGE.search(text):
                    add("WARN", "encoding", path, line, "Possible encoding damage")
                if prefix and text.lstrip().startswith(prefix):
                    body = text.lstrip()[len(prefix):].strip()
                    comments += 1
                    run = run + 1 if line == previous + 1 else 1
                    previous = line
                    longest = max(longest, run)
                    if MARKER.search(body) and not ISSUE.search(body):
                        add("ERROR", "bare-marker", path, line, "Task marker lacks issue reference")
                    if NARRATION.search(body):
                        add("WARN", "narration", path, line, "Comment may narrate history")
                    if code_like(body):
                        add("WARN", "disabled-code", path, line, "Comment may contain disabled code")
                else:
                    run = 0
        if longest > cfg["max_comment_run"]:
            add("WARN", "comment-run", path, 0, f"{longest} consecutive comment lines")
        if added >= cfg["density_min"] and comments / added > cfg["comment_density"]:
            add("WARN", "comment-density", path, 0, f"{comments} of {added} added lines are comments")
        if churn >= cfg["reindent_warn"]:
            add("WARN", "reindent", path, 0, f"{churn} whitespace-only changed lines")
        if hunks:
            stats[path] = dict(added=added, comments=comments, max_run=longest)
    return findings, stats


def selftest():
    cfg = DEFAULTS
    def rules(path, lines):
        diff = f"diff --git a/{path} b/{path}\n--- /dev/null\n+++ b/{path}\n@@ -0,0 +1,{len(lines)} @@\n" + "\n".join("+" + x for x in lines)
        return {f["rule"] for f in inspect(diff, cfg)[0]}
    cases = [
        (rules("a.cs", ["// TODO fix"]) == {"bare-marker"}, "unlinked marker"),
        (rules("a.cs", ["// TODO #42", "return 1;"]) == set(), "linked marker"),
        (rules("a.py", ["# return the path as a string"]) == set(), "prose"),
        ("disabled-code" in rules("a.cs", ["// return value;"]), "disabled code"),
        ("trailing-space" in rules("a.cs", ["var x = 1; "]), "whitespace"),
        (rules("a.md", ["hard break  "]) == set(), "markdown"),
        ("comment-run" in rules("a.cs", ["// note"] * 4), "comment run"),
        (not rules("a.unknown", ["// TODO later"]), "unknown language"),
        (len(parse("--- a/a.cs\n+++ b/a.cs\n@@ -0,0 +1 @@\n+x\n--- a/b.cs\n+++ b/b.cs\n@@ -0,0 +1 @@\n+y")) == 2, "multiple plain files"),
        (inspect("--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n- x\n+  x", cfg)[0][0]["sev"] == "WARN", "significant indentation"),
        (parse("--- a/a.cs\n+++ /dev/null\n@@ -1,2 +0,0 @@\n--- fake\n-diff --git a/x b/x") == [], "plain deletion"),
        (len(parse("diff --git a/a b/a\nBinary files a/a and b/a differ")) == 0, "binary"),
        (len(parse("diff --git a/a b/a\nold mode 100644\nnew mode 100755")) == 0, "mode"),
        ("whitespace-only" in {f["rule"] for f in inspect("--- a/a.cs\n+++ b/a.cs\n@@ -1 +1 @@\n- x\n+  x", cfg)[0]}, "indent"),
    ]
    try:
        parse("not a diff")
        cases.append((False, "invalid input"))
    except ValueError:
        cases.append((True, "invalid input"))
    for invalid in ("--- a/a.cs\n+++ b/a.cs\n@@ -0,0 +1 @@\n+x\n--- a/b.cs\n+++ b/b.cs",
                    "+++ b/a.cs", "--- a/a.cs\n+++ b/a.cs\n@@ broken",
                    "--- a/a.cs\n+++ b/a.cs\n@@ -1 +1 @@\n-x"):
        try:
            parse(invalid)
            cases.append((False, "malformed diff"))
        except ValueError:
            cases.append((True, "malformed diff"))
    failed = [name for ok, name in cases if not ok]
    print(f"selftest: {len(cases) - len(failed)}/{len(cases)} passed")
    for name in failed:
        print(f"FAIL {name}")
    return int(bool(failed))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--staged", action="store_true")
    source.add_argument("--base")
    source.add_argument("--stdin", action="store_true")
    source.add_argument("--selftest", action="store_true")
    parser.add_argument("--tip")
    parser.add_argument("--config")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--stat", action="store_true")
    args = parser.parse_args()
    if args.tip and not args.base:
        parser.error("--tip requires --base")
    if args.selftest:
        return selftest()
    cfg = {**DEFAULTS, "comments": dict(DEFAULTS["comments"])}
    try:
        if args.config:
            with open(args.config, encoding="utf-8-sig") as f:
                overrides = json.load(f)
            if not isinstance(overrides, dict) or set(overrides) - set(cfg):
                raise ValueError("Unknown configuration keys")
            comments = overrides.pop("comments", {})
            cfg.update(overrides)
            cfg["comments"].update(comments)
            for key in ("max_files", "max_added", "max_comment_run", "density_min", "reindent_warn"):
                if type(cfg[key]) is not int or cfg[key] < 1:
                    raise ValueError(f"{key} must be a positive integer")
            if not isinstance(cfg["comment_density"], (int, float)) or not 0 <= cfg["comment_density"] <= 1:
                raise ValueError("comment_density must be between 0 and 1")
            if type(cfg["require_lf"]) is not bool or not isinstance(cfg["ignore"], list) or not all(isinstance(x, str) for x in cfg["ignore"]):
                raise ValueError("Invalid require_lf or ignore")
            if not all(isinstance(k, str) and isinstance(v, str) for k, v in cfg["comments"].items()):
                raise ValueError("Invalid comments mapping")
        if args.stdin:
            diff = sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
        else:
            cmd = ["git", "-c", "core.fsmonitor=false", "-c", "core.quotepath=false",
                   "diff", "--no-ext-diff",
                   "--no-textconv", "--no-color", "--no-renames", "--unified=0"]
            if args.staged:
                cmd.append("--cached")
            if args.base:
                if args.base.startswith("-") or (args.tip and args.tip.startswith("-")):
                    raise ValueError("Refs cannot start with '-'")
                cmd.append(args.base)
                if args.tip:
                    cmd.append(args.tip)
            cmd.append("--")
            result = subprocess.run(cmd, capture_output=True, check=True,
                                    env=dict(os.environ, GIT_OPTIONAL_LOCKS='0'))
            diff = result.stdout.decode("utf-8", "surrogateescape")
        findings, stats = inspect(diff, cfg)
    except (OSError, ValueError, TypeError, AttributeError, SyntaxError, subprocess.CalledProcessError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(dict(findings=findings, stats=stats), indent=2))
    else:
        for f in findings:
            print(f"{f['sev']} {f['rule']} {f['file']}:{f['line']} {f['msg']}")
        if args.stat:
            for path, stat in stats.items():
                print(path, stat)
        print(f"{len(findings)} findings, {len(stats)} text files analyzed")
        if not stats:
            print("No text files analyzed; inspect the diff and coverage manually.")
    return int(any(f["sev"] == "ERROR" for f in findings))


if __name__ == "__main__":
    sys.exit(main())
