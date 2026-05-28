# Copyright (c) Microsoft Corporation.
# Licensed under the MIT license.

"""Tests that the regression receipts documentation file exists."""

from __future__ import annotations

from pathlib import Path


_DOC_PATH = Path(__file__).resolve().parent.parent.parent / "docs/usage/regression-receipts.md"


class TestRegressionReceiptsDocExists:
    """Validate the documentation file is present and non-empty."""

    def test_file_exists(self) -> None:
        assert _DOC_PATH.exists(), f"Documentation file not found at {_DOC_PATH}"

    def test_file_is_non_empty(self) -> None:
        assert _DOC_PATH.stat().st_size > 0, f"Documentation file is empty at {_DOC_PATH}"

    def test_file_contains_expected_sections(self) -> None:
        content = _DOC_PATH.read_text(encoding="utf-8")
        assert "fingerprint" in content, "Expected 'fingerprint' in documentation"
        assert "CI" in content, "Expected 'CI' in documentation"
