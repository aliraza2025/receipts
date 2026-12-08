# Changelog

## v0.1.2 - 2026-12-08

- Reject zero detectable effect, non-finite inputs, invalid alpha, and invalid power in the experiment-planning utility. The CLI now reports an argument error instead of a traceback for these cases.
- Preserve the documented 40% baseline / 15 percentage-point effect example at 173 participants per arm.
- Add eight deterministic regression tests to CI. These check numerical input behavior and do not evaluate agent output quality.
- Add contributor guidance, a scoped roadmap, issue forms, and a pull request template that distinguish proposed outcomes from observed evidence.

Earlier release notes: [v0.1.1](https://github.com/aliraza2025/receipts/releases/tag/v0.1.1), [v0.1.0](https://github.com/aliraza2025/receipts/releases/tag/v0.1.0).
