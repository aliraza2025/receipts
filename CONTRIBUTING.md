# Contributing to Receipts

Receipts is maintained by [Ali Raza](https://github.com/aliraza2025) under the MIT license. It is an early-stage collection of product management skills for AI agents. We welcome focused improvements that can be checked against evidence.

## Useful contributions

- A small, reproducible example where a skill invents support, loses a denominator, or mistakes a simulation for observed results.
- A before/after product document with public sources or explicitly synthetic inputs.
- An installation or compatibility report naming the agent, version, operating system, exact command, and observed outcome.
- A correction to the sample-size utility, with a regression test and a reference for a changed statistical method.

See [ROADMAP.md](ROADMAP.md) for scoped starting points. Open an issue before a large change so we can agree the problem and acceptance criteria. A report is useful even if you cannot provide a fix.

## Reproduce locally

Python 3.12+ and Bash are sufficient for repository checks. No model key or paid API is required for these commands:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
bash -n install.sh
python3 skills/experiment-receipts/scripts/sample_size.py --baseline 0.40 --mde 0.15
```

For an isolated installation, use a disposable project directory:

```sh
./install.sh claude --project /tmp/receipts-review
```

The installer replaces same-named skill directories at the chosen destination. Inspect it before installing into an existing project. The project option writes only to that destination. Re-running it is not a merge of local skill customizations.

## Evidence requirements

Label synthetic inputs explicitly. Keep real examples public, consented, and free of confidential information. Include the input, available evidence, expected behavior, actual behavior, and reproduction steps. If an agent produced the output, name the agent and model/version when available; label any manual edits. Do not present an expected example as an observed agent run.

Deterministic checks cover file structure, installation, and numerical behavior. A green CI run does not establish that an agent follows a skill or that its answers are correct. Behavioral changes need an observed run and human review, or a clear statement that this remains untested.

## Pull requests

Use one focused PR per problem, explain the before/after behavior, add relevant tests when executable behavior changes, and run the commands above. Keep upstream attribution and the MIT license. Disclose substantial AI assistance in the PR description and review the output yourself. The maintainer reviews scope, evidence, compatibility, and test results before merging. No review-time guarantee is made.
