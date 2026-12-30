---
name: project-gardener
description: "How do I prepare the project's documentation skill and checker?"
genre: reference
mode: DocumentMode
status: live
---

# Prepare the project gardener

Inspect installed doc-gardener capabilities and the project's documentation rules, scripts and CI.
Keep one local owner. During an audit, report gaps without writing.

| Existing setup | Action |
| --- | --- |
| Local documentation skill | Patch missing routes or checks in place. Preserve its name and IDs |
| Checker only | Document its actual command, scope and exit codes where used |
| Neither | Use existing guidance. Install the starter only for a demonstrated recurring need and a verified Python 3.10+ interpreter |
| No usable runtime | Keep the local rules and global self-check. Report the missing automation |

## Starter

For a justified new skill, copy only missing files to `.agents/skills/doc-gardener-tool/`.
Rename the entry file to `SKILL.md`. Keep the scripts directory intact.
For an existing skill without a checker, merge the command and copy only missing scripts.
Use its directory name in the command and required paths.
Outside `.agents/skills/<name>/`, adapt the root lookup before use.

| Source | Adapt before use |
| --- | --- |
| [Local skill](doc-gardener-tool/SKILL.md.in) | Use the verified command. Add project exceptions only |
| [Checker](doc-gardener-tool/scripts/check_docs.py) | Keep the existing project checker when present |
| [Scope](doc-gardener-tool/scripts/config.json) | Select required files, optional trees, exclusions and ID prefixes |
| [Limits](doc-gardener-tool/scripts/budgets.json) | Compare with global defaults. Preserve stricter local limits |
| [Baseline](doc-gardener-tool/scripts/doc_budget_baseline.json) | Start empty. Never copy another project's waivers |

Exclude private and vendored trees by directory name or project-relative path.
Required files are always checked. List only approved files.
The starter expects top-level metadata except in AGENTS.md.
Use H1 or H2 headings for decision and trap IDs such as D1 and P1.
Add a journal only if the project uses one.
For a native checker, omit unused starter files and replace the sample command and checks.
Name the local skill in AGENTS.md only when installed and relevant.

## Prove the setup

Run the documented command on the installed skill.
In isolation check one valid document and one deliberate error.
Verify the error is reported with its path and a failing exit code.
Run setup planning again. Preserve existing settings and approved exceptions.

## Optional requirements checks

When the project already uses Markdown requirements, enable optional checks in the
checker scope only if they save recurring review work. Add the bundled
`requirements_check.py` beside `check_docs.py` when adopting this option.
The default scope has no requirements checks.

Merge this property into the existing `config.json` object.

~~~json
{
  "requirements": {
    "paths": ["docs/requirements.md"],
    "entrypoints": ["README.md"]
  }
}
~~~

Use headings such as `## HIST-004 — Preserve history` and `Status: Accepted`.
Statuses are Draft, Proposed, Accepted, Deferred, Rejected and Superseded.
An accepted entry must use `### Acceptance criteria` followed by bullet points.
An optional `Evidence: [test](../tests/history.md)` links to supporting evidence.
Use `Superseded by: HIST-005` or `Depends on: HIST-005` for ID references.
The checker flags duplicate IDs, invalid status, missing acceptance criteria for
accepted entries, and missing or invalid successor and dependency IDs as errors.
Missing evidence, superseded dependencies, broken local links and files with no
recognized headings are advisory.
It ignores fenced examples and inline code links. Evidence locators and link
anchors still require human review. An evidence link does not prove a test passed.

If entrypoints are supplied, reachability follows local Markdown links in the
listed requirements files and entrypoints only. Add intermediate documents to
`entrypoints` when needed. Missing links and unreachable files are advisory.
Errors use exit 1 when enabled. Advice does not change the exit code.
The default checker behavior remains unchanged. This option does not enforce a new
requirements format on other documents.
