# Contributing to Agentic AI Security Lab

Start with the [community challenges](README.md#community-challenges) if you want a short, no-setup exercise. For a documentation correction or an ordinary bug, open a GitHub issue or pull request with one clear change and enough evidence for someone else to check it.

## What to include

- **Documentation:** identify the page and heading, what a reader would misunderstand, and the source or UI behavior you checked.
- **Bug report:** give the Lab commit or version, Python version, affected screen or command, and expected versus observed behavior. Use invented inputs and a clean local state directory if that still demonstrates the problem.
- **Patch:** keep it focused. Say which checks you ran and what remains unverified. For docs links, see the [link-audit guide](docs/link-audit.md). Follow the [README development setup](README.md#development) for the test suite relevant to your change.

## Keep evidence safe to share

Use synthetic identifiers, inputs, and outputs in public issues. Do not attach the [console state directory](docs/security-console.md#local-state-directory), raw run history, local target paths, credentials, or customer data. Share the smallest redacted example that explains the behavior. If a report concerns a real vulnerability, use the affected project's private reporting channel rather than putting details in a public issue.
