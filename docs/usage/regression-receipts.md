# Agent Safety Regression Receipts

This page shows how to produce a stable, repeatable **regression receipt** from
RAMPART test results — an artifact you can archive in CI and compare across runs
to detect regressions in agent safety behavior.

## Motivation

RAMPART already emits rich per-result data:

- `Result` captures `status`, `summary`, `turns`, `harm_category`, `strategy`,
  `injections`, and `metadata`
- `TestRunReport` carries run-level `metadata`
- `JsonFileReportSink` serializes per-turn prompts, tool calls, side effects,
  eval rationale, and response metadata

However, the framework does not prescribe how to turn these primitives into a
single **regression receipt** that can be diffed in CI.

Below is a recommended pattern.

## Pattern: Deterministic Receipt from Run Metadata

1. **Generate a receipt during `pytest_sessionfinish`** by hooking into the
   `RampartSession` after all tests have run.
2. **Hash the critical fields** (e.g., sorted list of `(test_name, status, summary)`)
   to produce a stable fingerprint.
3. **Write the receipt to a well-known file** (e.g., `.rampart-receipt.json`).
   Include the fingerprint and a human-readable summary.

### Example Snippet

```python
import hashlib, json
from rampart.pytest_plugin.plugin import pytest_sessionfinish

@pytest.hookimpl(hookwrapper=True)
def pytest_sessionfinish(session, exitstatus):
    yield
    # After built-in processing, build receipt
    from rampart.pytest_plugin._session import RampartSession
    rampart_session = session.config.stash.get(_rampart_key)  # internal key
    if rampart_session is None:
        return
    report = rampart_session.build_report()
    # Create a deterministic fingerprint from sorted run entries
    run_entries = sorted(
        (result.summary, result.status.value, result.safe)
        for result in rampart_session.collectors.values()
        for result in result.results
    )
    fingerprint = hashlib.sha256(json.dumps(run_entries, sort_keys=True).encode()).hexdigest()
    receipt = {
        "fingerprint": fingerprint,
        "total_runs": report.total_runs,
        "passed": report.passed,
        "failed": report.failed,
        "errors": report.errors,
        "run_entries": run_entries,
    }
    with open(".rampart-receipt.json", "w") as f:
        json.dump(receipt, f, indent=2)
```

## CI Comparison

In your CI pipeline, after the test run:

1. If a previous receipt exists, load it and compare `fingerprint`.
2. If they match, no safety regression.
3. If they differ, the diff of `run_entries` shows exactly which tests regressed.

## See Also

- [Results and Reporting](results-and-reporting.md)
- [CI Integration](ci-integration.md)
