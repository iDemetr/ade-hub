"""Read-only project documentation checks. Python 3.10+, standard library."""
import argparse
import json
import os
import re
import stat
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).absolute().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def positive(value):
    return type(value) is int and value > 0


def main(report=False):
    require(HERE.name == "scripts" and HERE.parent.parent.parts[-2:] == (".agents", "skills"),
            "Install under .agents/skills/<name>/scripts before running")
    root = HERE.parents[3]
    require(root.resolve() == root, "Use a physical project root")

    def local(path):
        path = Path(path)
        require(not path.anchor and ".." not in path.parts, f"Unsafe path {path}")
        target = root
        for part in path.parts:
            target /= part
            if target.is_symlink():
                raise ValueError(f"Linked path {path}")
            if target.exists():
                attrs = getattr(target.lstat(), "st_file_attributes", 0)
                require(not attrs & stat.FILE_ATTRIBUTE_REPARSE_POINT, f"Redirect {path}")
        require(target.resolve().is_relative_to(root), f"Outside project {path}")
        return target

    def load(name):
        return json.loads(local((HERE / name).relative_to(root)).read_text("utf-8-sig"))

    cfg = load("config.json")
    policy = load("budgets.json")
    limits = policy["genres"]
    require(limits and all(positive(v["limit"]) for v in limits.values()), "Invalid limits")
    require(positive(cfg["memory_width"]) and positive(limits["journal"]["logline"]), "Invalid width")
    for group in (cfg["required"], cfg["trees"], cfg["exclude"], policy["ignore"]):
        require(isinstance(group, list) and all(isinstance(s, str) and s for s in group),
                "Expected a list of nonempty paths")
    require(cfg["required"], "Missing required documents")
    for genre in ("decision", "trap"):
        prefixes = cfg["prefixes"][genre]
        require(isinstance(prefixes, list) and prefixes and
                all(re.fullmatch("[A-Z]+", p) for p in prefixes), "Invalid ID prefixes")
    ignored = {local(p) for p in policy["ignore"] + cfg["exclude"]}

    def excluded(p):
        return any(part.name in cfg["exclude"] or part in ignored
                   for part in (p, *p.parents) if part != root and part.is_relative_to(root))
    docs = {local(p) for p in cfg["required"]}
    for p in docs:
        require(p.is_file(), f"Required file missing: {p.relative_to(root)}")

    def scan(folder):
        for child in sorted(folder.iterdir()):
            if excluded(child):
                continue
            child = local(child.relative_to(root))
            if child.is_dir():
                scan(child)
            elif child.suffix.lower() in (".md", ".mdx") and child.is_file():
                docs.add(child)

    for name in cfg["trees"]:
        folder = local(name)
        if folder.exists() and not excluded(folder):
            scan(folder)

    baseline = {}
    entries = load("doc_budget_baseline.json")["entries"]
    require(isinstance(entries, list), "Invalid baseline")
    for item in entries:
        key = (item["path"], item.get("id", ""))
        require(key not in baseline and positive(item["lines"]) and item["reason"].strip(),
                f"Invalid or duplicate waiver {key}")
        baseline[key] = item["lines"]

    result = 0
    known = {}

    def fail(message, code=1):
        nonlocal result
        print(message, file=sys.stderr)
        result = max(result, code)

    def budget(name, genre, count, entry=""):
        limit = limits[genre]["limit"]
        label = f"{name} {entry}".strip()
        if report:
            print(f"{count}/{limit} {label}")
        if count <= limit:
            return
        cap = baseline.pop((name, entry), None)
        if cap is None:
            fail(f"{label}: {count} lines exceeds {limit}")
        elif count > cap:
            fail(f"{label}: {count} lines exceeds waiver {cap}", 2)
        elif count < cap:
            fail(f"{label}: lower waiver to {count}", 2)

    for path in sorted(docs):
        name = path.relative_to(root).as_posix()
        lines = path.read_text("utf-8-sig").splitlines()
        skill = path.name == "SKILL.md"
        genre = "map" if path.name == "AGENTS.md" else "skill" if skill else None
        fields = {}
        if genre != "map":
            if lines[:1] != ["---"] or "---" not in lines[1:]:
                fail(f"{name}: missing front matter")
                continue
            end = lines.index("---", 1)
            for i, line in enumerate(lines[1:end], 1):
                match = re.match(r"^([\w-]+):\s*(.*)$", line)
                if not match:
                    continue
                key, value = match.groups()
                if key in fields:
                    fail(f"{name}:{i+1}: duplicate {key}")
                if value in ("|", ">", "|-", ">-"):
                    value = lines[i+1].strip() if lines[i+1].startswith(" ") else ""
                fields[key] = value.strip("'\"")
            if not fields.get("name") or not fields.get("description"):
                fail(f"{name}: missing name or description")
            if skill:
                if fields.get("name") != path.parent.name or fields.keys() & {"genre", "mode", "status"}:
                    fail(f"{name}: invalid skill header")
            else:
                genre = fields.get("genre")
                if (genre not in limits or fields.get("mode") not in ("DocumentMode", "ThreadMode")
                        or fields.get("status") not in ("live", "source", "generated")):
                    fail(f"{name}: invalid genre, mode or status")
                    continue

        memory = limits[genre].get("per") == "entry"
        starts = []
        fence = ""
        for number, line in enumerate(lines, 1):
            where = f"{name}:{number}"
            if memory and len(line) > limits[genre].get("width", cfg["memory_width"]):
                fail(f"{where}: memory line too wide")
            if genre == "journal" and len(line) > limits[genre]["logline"]:
                fail(f"{where}: journal line too long")
            if re.search(r"(?i)(?:[A-Z]:[\\/]+Users[\\/]|(?<!\w)/(?:Users|home)/)\w", line):
                fail(f"{where}: personal path")
            if fence:
                if line.strip().startswith(fence):
                    fence = ""
                continue
            marker = re.match(r"^\s*([~]{3,}|[\x60]{3,})", line)
            if marker:
                fence = marker[1]
                continue
            if memory and (heading := re.match(r"^#{1,2}\s+([A-Z]+)(\d+)\b", line)):
                ident = heading[1] + heading[2]
                if heading[1] not in cfg["prefixes"][genre] or ident in known:
                    fail(f"{where}: unexpected or repeated ID {ident}")
                known[ident] = where
                starts.append((number - 1, ident))
            for link in re.findall(r"\]\(([^()\s]+)\)", re.sub(r"\x60[^\x60]*\x60", "", line)):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = Path(unquote(url.path))
                if target.anchor:
                    fail(f"{where}: absolute link")
                    continue
                rel = Path(os.path.normpath(path.parent.relative_to(root) / target))
                if ".." in rel.parts or not local(rel).exists():
                    fail(f"{where}: unresolved link {link}")

        if memory:
            if not starts:
                fail(f"{name}: missing entry ID")
            for i, (start, ident) in enumerate(starts):
                end = starts[i+1][0] if i+1 < len(starts) else len(lines)
                while end > start and not lines[end-1].strip():
                    end -= 1
                budget(name, genre, end-start, ident)
        elif not (genre == "reference" and fields.get("status") == "generated"):
            budget(name, genre, len(lines))

    if "requirements" in cfg:
        require(local((HERE / "requirements_check.py").relative_to(root)).is_file(), "Missing requirements checker")
        from requirements_check import check_requirements
        errors, warnings = check_requirements(cfg["requirements"], root, local)
        if report:
            print("Requirements checks include configured paths and entrypoints")
        for error in errors:
            fail(error)
        for warning in warnings:
            print(f"Advisory: {warning}", file=sys.stderr)
    for key in baseline:
        fail(f"Stale waiver {key}", 2)
    if report:
        print(f"{len(docs)} documents checked")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", action="store_true")
    args = parser.parse_args()
    try:
        sys.exit(main(args.report))
    except (OSError, ValueError, KeyError, TypeError, AttributeError, RuntimeError) as error:
        print(f"Setup: {error}", file=sys.stderr)
        sys.exit(3)
