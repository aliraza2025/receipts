# Receipts roadmap

These are proposed improvements, not completed features or adoption claims. Maintainer: Ali Raza. Scope is deliberately narrow: improve evidence handling in product work.

| Priority | Problem | Proposed contribution | Acceptance criteria |
|---|---|---|---|
| 1 | Structural validation cannot tell whether an agent follows a skill | Add a small, public behavioral evaluation set | Each case has input, evidence, expected labels, forbidden claims, and a human scoring rubric; observed runs identify model/version; expected outputs are never reported as measured accuracy |
| 2 | Agent activation and compatibility vary | Add reproducible Claude Code, Codex, and Cursor reports | Record date, agent/version, OS, exact install command, explicit skill invocation, observed output, and failures; separate successful copying from successful activation |
| 3 | Product examples can hide denominator or provenance errors | Add worked metric, PRD, and experiment examples | Clearly label real versus synthetic data, link public sources where applicable, retain denominators and uncertainty, and explain a decision the output supports |
| 4 | Contributors need reliable utility and installation checks | Extend deterministic regression coverage | Test a reported failure, show the fix, keep execution isolated from a user's real skills directories, and avoid claims about model behavior |

## How to start

Choose one row, open an issue describing a bounded example, and link a proposed input or reproduction. Use the [contribution guide](CONTRIBUTING.md). Small corrections with evidence are preferable to adding many overlapping skills.

## Boundaries

Receipts does not independently verify source truth, replace expert review, or guarantee an agent will comply with instructions. No downstream-dependency, download, or user-outcome claim is implied by the roadmap. Reconsider priorities when external users provide concrete feedback.
