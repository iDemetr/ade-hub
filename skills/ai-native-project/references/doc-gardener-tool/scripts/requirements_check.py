"""Optional, read-only checks for lightweight Markdown requirements."""
import os
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

HEADING = re.compile(r"^##\s+([A-Z][A-Z0-9]*-\d+)\s+[—–-]\s+\S")
ID = re.compile(r"\b[A-Z][A-Z0-9]*-\d+\b")
STATUSES = {"Draft", "Proposed", "Accepted", "Deferred", "Rejected", "Superseded"}
LINK = re.compile(r"\]\(([^()\s]+)\)")


def visible_lines(text):
    """Yield numbered lines outside fenced code blocks."""
    fence = ""
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"^\s*([`]{3,}|~{3,})", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = ""
            continue
        if marker:
            fence = marker[1]
            continue
        yield number, line


def check_requirements(options, root, local):
    """Return errors and advisory messages. Paths are explicit and resolved by the caller."""
    errors, warnings = [], []
    if not isinstance(options, dict):
        raise ValueError("Requirements settings must be an object")
    paths = options.get("paths", [])
    entrypoints = options.get("entrypoints", [])
    if not all(isinstance(group, list) and all(isinstance(s, str) and s for s in group)
               for group in (paths, entrypoints)):
        raise ValueError("Requirements paths and entrypoints must be lists of nonempty paths")
    ids, statuses, graph = {}, {}, {}
    references = []
    for name in dict.fromkeys(paths + entrypoints):
        path = local(name)
        if not path.is_file():
            errors.append(f"{name}: document missing")
            continue
        lines = list(visible_lines(path.read_text("utf-8-sig")))
        if name in paths and not any(HEADING.match(line) for _, line in lines):
            warnings.append(f"{name}: no recognized requirement headings")
        current = None
        section = False
        for number, line in (lines + [(0, "## ")] if name in paths else []):
            where = f"{name}:{number}"
            heading = HEADING.match(line)
            if re.match(r"^##\s+[A-Z][A-Z0-9]*-", line) and not heading:
                warnings.append(f"{where}: malformed requirement heading")
            if line.startswith("## "):
                if current:
                    ident, loc, status, acceptance, successor, evidence = current
                    statuses[ident] = status
                    if status not in STATUSES:
                        errors.append(f"{loc}: {ident} missing or invalid status {status}")
                    if status == "Accepted" and not acceptance:
                        errors.append(f"{loc}: {ident} missing acceptance criteria")
                    if status == "Accepted" and not evidence:
                        warnings.append(f"{loc}: {ident} has no evidence reference")
                    if status == "Superseded" and not successor:
                        errors.append(f"{loc}: {ident} missing successor ID")
                current = None
                section = False
                if heading:
                    ident = heading[1]
                    if ident in ids:
                        errors.append(f"{where}: duplicate {ident} (first at {ids[ident]})")
                    else:
                        ids[ident] = where
                    current = [ident, where, None, False, False, False]
                continue
            if current:
                status = re.match(r"^Status:\s*(.*?)\s*$", line, re.I)
                if status:
                    if current[2] is not None:
                        errors.append(f"{where}: repeated status")
                    current[2] = status[1]
                if line.startswith("### "):
                    section = line.strip().lower() == "### acceptance criteria"
                elif section and re.match(r"^\s*[-*+]\s+\S", line):
                    current[3] = True
                successor = re.match(r"^Superseded by:\s*(.*)", line, re.I)
                if successor:
                    current[4] = bool(ID.search(successor[1]))
                if re.match(r"^Evidence:\s*\S", line, re.I):
                    current[5] = True
                ref = re.match(r"^(Superseded by|Depends on):\s*(.*)", line, re.I)
                if ref:
                    if not ID.findall(ref[2]):
                        errors.append(f"{where}: invalid {ref[1]} reference")
                    references.extend((current[0], where, target, ref[1].lower())
                                      for target in ID.findall(ref[2]))
        graph[path] = set()
        for number, line in lines:
            clean = re.sub(r"[`][^`]*[`]", "", line)
            for link in LINK.findall(clean):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = Path(unquote(url.path))
                if target.anchor:
                    warnings.append(f"{name}:{number}: absolute link {link}")
                    continue
                rel = Path(os.path.normpath(path.parent.relative_to(root) / target))
                if ".." in rel.parts:
                    warnings.append(f"{name}:{number}: outside link {link}")
                    continue
                resolved = local(rel)
                if not resolved.exists():
                    warnings.append(f"{name}:{number}: unresolved link {link}")
                else:
                    graph[path].add(resolved)
    for ident, where, ref, kind in references:
        if ref not in ids or ref == ident:
            errors.append(f"{where}: invalid requirement reference {ref}")
        elif kind == "depends on" and statuses.get(ref) == "Superseded":
            warnings.append(f"{where}: dependency {ref} is superseded")
    if entrypoints:
        reached = set()
        pending = [local(name) for name in entrypoints]
        while pending:
            path = pending.pop()
            if path not in reached:
                reached.add(path)
                pending.extend(graph.get(path, ()))
        for path in (local(name) for name in paths):
            if path not in reached:
                warnings.append(f"{path.relative_to(root)}: unreachable from entrypoints")
    return errors, warnings
