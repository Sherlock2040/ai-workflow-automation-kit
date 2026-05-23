from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from repo_signal_audit import audit, score


class RepoSignalAuditTest(unittest.TestCase):
    def test_empty_repo_scores_zero(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            results = audit(Path(temp_dir))
            self.assertEqual(score(results), 0)

    def test_repo_with_core_files_scores_above_minimum(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "README.md").write_text("# Demo\n", encoding="utf-8")
            (root / "LICENSE").write_text("MIT\n", encoding="utf-8")
            (root / "SUPPORT.md").write_text("# Support\n", encoding="utf-8")
            (root / "SECURITY.md").write_text("# Security\n", encoding="utf-8")
            (root / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True)
            workflow_dir = root / ".github" / "workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "test.yml").write_text("name: test\n", encoding="utf-8")

            self.assertGreaterEqual(score(audit(root)), 70)


if __name__ == "__main__":
    unittest.main()
