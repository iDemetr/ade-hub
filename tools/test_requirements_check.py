"""In-memory checks for the optional requirements checker. Run with python -B."""
import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

SOURCE = Path(__file__).absolute().parents[1] / (
    "skills/ai-native-project/references/doc-gardener-tool/scripts/requirements_check.py"
)
spec = importlib.util.spec_from_file_location("requirements_check", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RequirementsTests(unittest.TestCase):
    def check(self, files, options):
        root = Path(__file__).absolute().parent / "fiction"
        contents = {root / name: text for name, text in files.items()}

        def local(name):
            path = Path(name)
            if path.anchor or ".." in path.parts:
                raise ValueError("Unsafe path")
            return root / path

        with patch.object(Path, "is_file", lambda path: path in contents), \
             patch.object(Path, "exists", lambda path: path in contents), \
             patch.object(Path, "read_text", lambda path, *args: contents[path]):
            return module.check_requirements(options, root, local)

    def test_valid_and_fenced_examples(self):
        files = {
            "README.md": "[Requirements](requirements.md)",
            "requirements.md": """## HIST-004 — Preserve history
Status: Accepted
### Acceptance criteria
- Keep the last snapshot.
Evidence: [test](test.md)
~~~md
## HIST-004 — Example
Status: Invalid
~~~
""",
            "test.md": "Evidence",
        }
        errors, warnings = self.check(files, {
            "paths": ["requirements.md"], "entrypoints": ["README.md"]
        })
        self.assertEqual((errors, warnings), ([], []))

    def test_errors_and_advice(self):
        files = {"requirements.md": """## HIST-004 — History
Status: Accepted
### Acceptance criteria
No bullets.
Depends on: HIST-999
Depends on: TBD
## HIST-4 Preserve history
## HIST-004 — Duplicate
Status: Wrong
## HIST-005 — Old
Status: Superseded
Superseded by: TBD
## HIST-006 — Follow-up
Status: Proposed
Depends on: HIST-005
[missing](missing.md)
""", "README.md": "No link"}
        errors, warnings = self.check(files, {
            "paths": ["requirements.md"], "entrypoints": ["README.md"]
        })
        for phrase in ("duplicate", "acceptance", "invalid status", "successor",
                       "invalid requirement reference", "invalid Depends on"):
            self.assertTrue(any(phrase in message for message in errors), phrase)
        for phrase in ("evidence", "unresolved", "superseded", "unreachable", "malformed requirement heading"):
            self.assertTrue(any(phrase in message for message in warnings), phrase)

    def test_no_recognized_headings(self):
        errors, warnings = self.check({"requirements.md": "## HIST-OO4 — Typo"},
                                      {"paths": ["requirements.md"]})
        self.assertEqual(errors, [])
        self.assertTrue(any("no recognized" in message for message in warnings))

    def test_invalid_configuration(self):
        with self.assertRaises(ValueError):
            self.check({}, {"paths": "requirements.md"})
        with self.assertRaises(ValueError):
            self.check({}, {"paths": ["../outside.md"]})


if __name__ == "__main__":
    unittest.main()
