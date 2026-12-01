# HOP Design agent router

Load one skill for the task.

- [Use HOP](.agents/skills/hop-design-user/SKILL.md) to prepare requests, inspect results, or retrieve materials.
- [Maintain HOP](.agents/skills/hop-maintainer/SKILL.md) to change or review the repository.

Follow the [task index](docs/index.md) for reader-facing workflows and the
[maintainer map](docs/dev/README.md) for code ownership.

## Find the contract

- For molecular terms and stages, see the [construction model](docs/start/mental-model.md) and [concept index](docs/language/ontology.md).
- For dependency direction, see the [architecture](ARCHITECTURE.md) and [decision records](docs/architecture/decisions/).
- For validation and coordinates, see the [design contract](DESIGN.md) and [invariants](docs/language/relationships-and-invariants.md).
- For identity and replay, see the [reliability contract](RELIABILITY.md).

## Verify changes

Run focused checks and choose the gate in the
[verification guide](docs/dev/performance/verification.md#choose-the-verification-boundary).
Use its scope in the handoff. Use the owning study’s checks for manuscript-only work.

## Repository boundary

Keep public code independent of local paths, private study data, caller policy,
and neighboring repositories. Author the payload once and derive its complement.
