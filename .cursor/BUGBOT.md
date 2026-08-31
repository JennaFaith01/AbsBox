# Bugbot review checklist (AbsBox demo)

Aligned with `agent-conventions/` extractions. Bugbot does **not** load `.cursor/rules/*.mdc` — keep this file (and/or Cursor dashboard rules) in sync when conventions change.

## Correctness

- [ ] New logic stays in the Python client (builders, validation, analytics, readers) — no reimplemented waterfall/amortization/pricing engine.
- [ ] Deal/assumption shapes match existing tags (`mk*` / CPR·CDR·Recovery / waterfall action lists).
- [ ] Public helpers exported via `absbox/__init__.py` only when intentional.
- [ ] Numeric tests use tolerance helpers (`closeTo`, etc.) or explicit precision — not brittle full-blob equality unless golden files are the project norm.

## API & naming

- [ ] Builders named `mk…`; runs `run…`; readers `read…`.
- [ ] Assumption keys use established shorthand (`CPR`, `CDR`, `PSA`, `Rate`, `Lag`, …).
- [ ] No invented waterfall/collection synonyms.

## Errors & validation

- [ ] Client failures use `AbsboxError` / `VersionMismatch` / `EngineError` as appropriate — not bare `Exception`.
- [ ] New `mk*` match failures use `RuntimeError` with `failed to match …`.
- [ ] User scalars/dates validated with `validation.py` (`vNum`, `vDate`, …) where builders accept input.

## Testing

- [ ] Tests under `absbox/tests/` with an existing pytest marker (`analytics`, `pool`, `asset`, …).
- [ ] Synthetic fixtures only — no proprietary loan tapes.
- [ ] Prefer offline unit tests for pure helpers; engine calls only when required.

## Security / safety

- [ ] No secrets committed (API keys, private engine credentials).
- [ ] No license header removal; Apache-2.0 notices preserved.

## Domain / model risk (flag for humans)

- [ ] CPR/CDR/PSA/recovery semantics and units look intentional — **human must confirm** market meaning.
- [ ] Scenario labels and pricing/IRR inputs match the story being told — **human judgment**.
- [ ] Changes that alter cashflow economic outcomes need desk review even if tests pass.

## Style

- [ ] Match surrounding AbsBox style; avoid drive-by refactors and dependency upgrades in the same PR.
