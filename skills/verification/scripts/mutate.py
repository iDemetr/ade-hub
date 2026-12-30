"""Explicit, single-test pytest mutation probe. See references/mutation-probe.md."""
from __future__ import annotations

import hashlib
import importlib
import json
from pathlib import Path
import sys

import pytest

_declaration = None
_state = {}


def mutation(dotted, replacement, *, test, assertion):
    """Declare one module-level callable and the exact expected assertion."""
    global _declaration
    if _declaration is not None:
        raise ValueError("Declare exactly one mutation per run")
    if not callable(replacement) or not test or not assertion:
        raise ValueError("A callable, test node ID and assertion message are required")
    _declaration = (dotted, replacement, test, assertion)


def pytest_addoption(parser):
    group = parser.getgroup("mutation probe")
    group.addoption("--mutation-probe")
    group.addoption("--mutation-mode", choices=("baseline", "mutant"))
    group.addoption("--mutation-record")
    group.addoption("--mutation-baseline")
    group.addoption("--mutation-report")


def _digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _write_new(path, value):
    with open(path, "x", encoding="utf-8") as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.write("\n")


def pytest_configure(config):
    probe = config.getoption("--mutation-probe")
    mode = config.getoption("--mutation-mode")
    if not probe or not mode:
        raise pytest.UsageError("Specify --mutation-probe and --mutation-mode")
    record = config.getoption("--mutation-record")
    baseline = config.getoption("--mutation-baseline")
    if mode == "baseline" and (not record or baseline or config.getoption("--mutation-report")):
        raise pytest.UsageError("Baseline requires --mutation-record only")
    if mode == "mutant" and (not baseline or record):
        raise pytest.UsageError("Mutant requires --mutation-baseline, without --mutation-record")
    try:
        probe_module = importlib.import_module(probe)
        if _declaration is None:
            raise ValueError("Probe did not declare a mutation")
        dotted, replacement, test, assertion = _declaration
        module_name, sep, attr = dotted.rpartition(".")
        if not sep or not module_name:
            raise ValueError("Target must be a module-level callable")
        module = sys.modules.get(module_name)
        if module is None:
            raise ValueError("Import the target module in the probe")
        original = getattr(module, attr)
        if not callable(original):
            raise ValueError("Target is not callable")
        state = dict(mode=mode, record=record, baseline=baseline,
                     report=config.getoption("--mutation-report"), hits=0,
                     active=None, reports=[], collection_errors=[],
                     identity=dict(target=dotted, test=test, assertion=assertion,
                                   target_hash=_digest(module.__file__),
                                   probe_hash=_digest(probe_module.__file__)))
        _state.clear()
        _state.update(state)
        if mode == "mutant":
            with open(baseline, encoding="utf-8") as stream:
                prior = json.load(stream)
            if not isinstance(prior, dict) or type(prior.get("hits")) is not int or prior["hits"] < 1:
                raise ValueError("Baseline lacks target-call evidence")
            if prior.get("verdict") != "BASELINE" or not isinstance(prior.get("identity"), dict) or prior["identity"].get(
                    "declaration") != state["identity"]:
                raise ValueError("Baseline does not match this probe and target")
            state["prior"] = prior
            _state["prior"] = prior

        def tracked(*args, **kwargs):
            if _state["active"] == test:
                _state["hits"] += 1
            fn = replacement if mode == "mutant" else original
            return fn(*args, **kwargs)

        setattr(module, attr, tracked)
        config.add_cleanup(lambda: setattr(module, attr, original))
    except (OSError, ValueError, AttributeError, ImportError) as exc:
        raise pytest.UsageError(f"MUTATION INCONCLUSIVE: {exc}") from exc


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_call(item):
    _state["active"] = item.nodeid
    try:
        yield
    finally:
        _state["active"] = None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    signature = None
    if (call.when == "call" and call.excinfo and call.excinfo.type is AssertionError
            and call.excinfo.traceback[-1].path.resolve() == item.path.resolve()):
        signature = str(call.excinfo.value)
    outcome = "xfail" if hasattr(report, "wasxfail") else report.outcome
    _state["reports"].append((item.nodeid, report.when, outcome, signature))


def pytest_collectreport(report):
    if report.failed:
        _state.setdefault("collection_errors", []).append(report.nodeid)


def _verdict(session, exitstatus):
    identity = _state["identity"]
    test = identity["test"]
    items = list(session.items)
    if len(items) != 1 or items[0].nodeid != test:
        return "INCONCLUSIVE", "Select exactly the declared test node"
    evidence = dict(declaration=identity, test_hash=_digest(items[0].path))
    if _state["collection_errors"] or not _state["hits"]:
        return "INCONCLUSIVE", "Collection failed or target was not called in the test"
    reports = _state["reports"]
    if len(reports) != 3 or [r[1] for r in reports] != ["setup", "call", "teardown"]:
        return "INCONCLUSIVE", "Incomplete or repeated test phases"
    if any(r[0] != test for r in reports) or reports[0][2] != "passed" or reports[2][2] != "passed":
        return "INCONCLUSIVE", "Setup or teardown did not pass"
    if _state["mode"] == "mutant" and evidence != _state["prior"].get("identity"):
        return "INCONCLUSIVE", "Test or baseline identity changed"
    _state["evidence"] = evidence
    call = reports[1]
    if exitstatus == 0 and call[2] == "passed":
        return ("BASELINE" if _state["mode"] == "baseline" else "SURVIVED"), "Test passed"
    if (_state["mode"] == "mutant" and exitstatus == 1 and call[2] == "failed"
            and call[3] == identity["assertion"]):
        return "KILLED", "Expected assertion failed after the target was called"
    return "INCONCLUSIVE", "Failure did not match the expected assertion or runner status"


def pytest_sessionfinish(session, exitstatus):
    if "identity" not in _state:
        return
    try:
        verdict, reason = _verdict(session, int(exitstatus))
        result = dict(verdict=verdict, reason=reason, hits=_state["hits"],
                      identity=_state.get("evidence"))
        if verdict == "BASELINE":
            _write_new(_state["record"], result)
        if _state["report"]:
            _write_new(_state["report"], result)
    except (OSError, ValueError) as exc:
        verdict, reason = "INCONCLUSIVE", f"Could not record evidence: {exc}"
    _state["summary"] = f"MUTATION {verdict}: {reason}"
    if verdict == "INCONCLUSIVE" and int(exitstatus) in (0, 1):
        session.exitstatus = 3


def pytest_terminal_summary(terminalreporter):
    if "summary" in _state:
        terminalreporter.write_line(_state["summary"])
