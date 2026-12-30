---
name: pytest-mutation
description: Run the single-test pytest probe and interpret its evidence.
genre: reference
mode: DocumentMode
status: live
---

# pytest mutation probe

Use [mutate.py](../../scripts/mutate.py) as a pytest plugin in disposable isolation.
Inspect all imports, fixtures, plugins and test effects before running it.
Use a fresh interpreter for each run. Make the scripts directory and the probe
module importable using the isolated environment's Python path.

Create a probe module in the disposable workspace. Import the real target module
before declaring the fault. The target must be a module-level callable.

~~~python
import example.rules
from mutate import mutation

mutation(
    "example.rules.limit",
    lambda value: value + 1,
    test="tests/test_rules.py::test_limit",
    assertion="limit must preserve the boundary",
)
~~~

The selected test should raise an AssertionError with that exact message when
the intended rule fails. An explicit `raise AssertionError("limit must preserve the boundary")`
after checking the condition avoids pytest's rewritten assertion details.
Choose a unique message for the intended assertion. Do not change a good test
solely to fit the probe. If the signature cannot be matched reliably, inspect
the failure manually and leave the automated verdict inconclusive.

Run from the same isolated project root with the exact node ID in both commands.
The paths below are new files in the disposable workspace.

~~~text
python -m pytest -p mutate --mutation-probe myprobe --mutation-mode baseline --mutation-record baseline.json tests/test_rules.py::test_limit
python -m pytest -p mutate --mutation-probe myprobe --mutation-mode mutant --mutation-baseline baseline.json --mutation-report result.json tests/test_rules.py::test_limit
~~~

Baseline creates its record only after the selected test passes and calls the target.
The mutant checks the recorded target, probe and test file hashes, then replaces
the callable for the run. The wrapper counts calls during the selected test only.
The original callable is restored at pytest cleanup.

A killed verdict requires the exact AssertionError message and a final traceback
frame in the selected test file. This does not prove causation if another
assertion in that file uses the same message after the target was called.

A killed run normally exits with pytest's failure status. Read the verdict and
result file as well as the test output. A failed setup or teardown, skipped or
empty selection, collection error, missing call, mismatched assertion or runner
failure supplies no verdict of effectiveness. Usage errors may prevent a report.
Existing output files are never overwritten. Choose new paths for another run.

This probe does not cover imported aliases captured before patching, methods,
async execution after the test call, or work in another process. Verify the
actual call site and use another isolated method when necessary. Hashes cover
the three named files, not all dependencies or environment changes.
