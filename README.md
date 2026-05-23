# AI Workflow Automation Kit

Starter kit for turning repository maintenance and developer workflows into repeatable automation.

This repo is designed as a practical demo of the work I sell: focused automation, GitHub Actions, scripts, and small internal tools that save engineering time.

## What this includes

- A no-dependency repository signal audit script
- A GitHub Actions workflow that runs the audit and tests
- A paid support issue template for scoped automation work
- Example output that shows how workflow gaps become an action plan

## Quick start

Run the audit against this repo:

```bash
python3 scripts/repo_signal_audit.py --repo .
```

Run tests:

```bash
python3 -m unittest discover -s tests -v
```

Fail a CI job when the repository score is below a threshold:

```bash
python3 scripts/repo_signal_audit.py --repo . --min-score 70
```

## What the audit checks

- README presence
- License presence
- GitHub Actions workflow presence
- Issue template presence
- Support instructions
- Security policy
- Funding configuration

The script is intentionally small so it can be adapted to private repositories, internal standards, or client-specific workflow checks.

## Example

See [examples/sample-report.md](examples/sample-report.md) for the expected report format.

## Paid support

Need this adapted to your repository or workflow?

- **$99 repository workflow audit**: one actionable report with the highest-leverage fixes
- **$299 automation setup**: one GitHub Action, script, or integration shipped
- **$999 mini-tool sprint**: one small internal tool, documented and ready to run

Start here: [open a paid support request](https://github.com/Sherlock2040/ai-workflow-automation-kit/issues/new/choose).

Do not include secrets, tokens, private keys, credentials, or `.env` values in GitHub issues.

## Roadmap

- Add more workflow checks for releases, dependency updates, and docs freshness
- Add reusable GitHub Actions snippets
- Add AI-assisted triage examples that run from local files or explicit inputs

## License

MIT
