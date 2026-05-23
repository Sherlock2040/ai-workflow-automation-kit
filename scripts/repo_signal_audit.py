#!/usr/bin/env python3
"""Audit a repository for basic public trust and workflow signals."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class CheckResult:
    name: str
    passed: bool
    message: str
    recommendation: str


def _exists_any(root: Path, candidates: tuple[str, ...]) -> bool:
    return any((root / candidate).exists() for candidate in candidates)


def _has_workflows(root: Path) -> bool:
    workflow_dir = root / ".github" / "workflows"
    if not workflow_dir.is_dir():
        return False
    return any(workflow_dir.glob("*.yml")) or any(workflow_dir.glob("*.yaml"))


def audit(root: Path) -> list[CheckResult]:
    root = root.resolve()
    return [
        CheckResult(
            "README",
            _exists_any(root, ("README.md", "README.rst", "README.txt")),
            "A README gives visitors the first explanation of the project.",
            "Add a README with the problem, quick start, examples, and support path.",
        ),
        CheckResult(
            "License",
            _exists_any(root, ("LICENSE", "LICENSE.md", "COPYING")),
            "A license makes reuse expectations clear.",
            "Add a license before asking users to adopt or contribute.",
        ),
        CheckResult(
            "GitHub Actions",
            _has_workflows(root),
            "Automation shows the project is maintained and repeatable.",
            "Add at least one workflow for tests, linting, releases, or repo checks.",
        ),
        CheckResult(
            "Issue templates",
            (root / ".github" / "ISSUE_TEMPLATE").is_dir(),
            "Issue templates help convert vague requests into actionable inputs.",
            "Add templates for bug reports, feature requests, or paid support.",
        ),
        CheckResult(
            "Support instructions",
            _exists_any(root, ("SUPPORT.md", ".github/SUPPORT.md")),
            "Support instructions tell users how to get help.",
            "Add SUPPORT.md with free and paid support paths.",
        ),
        CheckResult(
            "Security policy",
            _exists_any(root, ("SECURITY.md", ".github/SECURITY.md")),
            "A security policy reduces the chance of secrets being posted publicly.",
            "Add SECURITY.md with safe reporting guidance.",
        ),
        CheckResult(
            "Funding configuration",
            _exists_any(root, (".github/FUNDING.yml", ".github/FUNDING.yaml")),
            "Funding links make sponsorship or paid support easy to find.",
            "Add .github/FUNDING.yml after Sponsors or external payment links are ready.",
        ),
    ]


def score(results: list[CheckResult]) -> int:
    if not results:
        return 0
    passed = sum(1 for result in results if result.passed)
    return round((passed / len(results)) * 100)


def markdown_report(root: Path, results: list[CheckResult]) -> str:
    lines = [
        f"# Repository signal audit: {root.resolve().name}",
        "",
        f"Score: **{score(results)} / 100**",
        "",
        "| Signal | Status | Recommendation |",
        "| --- | --- | --- |",
    ]
    for result in results:
        status = "PASS" if result.passed else "FIX"
        recommendation = "No action needed." if result.passed else result.recommendation
        lines.append(f"| {result.name} | {status} | {recommendation} |")
    lines.extend(
        [
            "",
            "Use the missing signals as a short action plan for improving trust, maintainability, and conversion.",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit repository trust and automation signals.")
    parser.add_argument("--repo", default=".", help="Repository path to audit.")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of Markdown.")
    parser.add_argument("--min-score", type=int, default=None, help="Fail when score is below this value.")
    args = parser.parse_args(argv)

    root = Path(args.repo)
    if not root.exists() or not root.is_dir():
        print(f"Repository path does not exist or is not a directory: {root}", file=sys.stderr)
        return 2

    results = audit(root)
    current_score = score(results)
    if args.json:
        print(json.dumps({"score": current_score, "checks": [asdict(result) for result in results]}, indent=2))
    else:
        print(markdown_report(root, results))

    if args.min_score is not None and current_score < args.min_score:
        print(f"Score {current_score} is below required minimum {args.min_score}.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
