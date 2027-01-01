# Contributing

The project is small on purpose. Improvements should make the operator's workflow easier to use, easier to verify or safer by default.

For a bug, open an issue with the smallest fictional reproduction. For a new feature, describe the business problem, the intended behavior, and how you would verify it. Please discuss substantial changes before implementing them.

## Local development

- Use Python 3.11 or newer. The CLI has no runtime dependencies.
- Clone or fork the repository; create a separate branch for your change.
- Use fictional data and a temporary workspace; never commit your initialized workspace.
- Run `python3 -m unittest discover -s tests -v`.
- Update the relevant documentation and add a test for a behavior change.

A good pull request includes the problem, a focused change, a reproduction or test, and any limitation it leaves behind. Keep unrelated refactors separate. AI-assisted contributions are welcome if the submitter understands the change and has verified it; generated volume is not itself useful.

## Safety and privacy

Never put production receipts, client names, screenshots, access tokens, private messages, real datasets or confidential business records into issues, pull requests, examples or fixtures. Use a synthetic reproduction. Do not submit suspected vulnerabilities through an ordinary public issue; follow [SECURITY.md](SECURITY.md).

By submitting a contribution, you agree to license that contribution under the project's [MIT License](LICENSE) and confirm you have the right to contribute it.
