# RAMPART-exploration-20260528

This repo is a learning experiment by Steven Li based on [microsoft/RAMPART](https://github.com/microsoft/RAMPART).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `docs/usage/regression-receipts.md` – a new documentation page that shows how to hash test results into a deterministic fingerprint and store the receipt as a JSON file.
- Added `tests/unit/test_docs_exist.py` – a minimal unit test that checks the new doc file exists, is non-empty, and contains expected keywords.
- Two files added, roughly 120 lines total (50 of documentation, 70 of test code).

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/microsoft/RAMPART).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: microsoft/RAMPART
Upstream commit at fork time: 5d2fb3e1dbdb0dc1b70f1c8161a2c4fc3d622fed
