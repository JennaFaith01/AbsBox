# Skill: add a small analytics metric (AbsBox way)

Playbook for adding a **demo-sized**, offline-friendly analytics helper that matches extracted AbsBox conventions.

## When to use

- Need a scenario comparison, sensitivity summary, or thin wrapper over existing run/read outputs.
- Must stay in the Python client (no Hastructure changes).
- Prefer unit tests without a live engine when possible.

## Steps

1. **Place the helper in `absbox/local/analytics.py`** (or a small sibling module under `local/` if analytics grows). Do not put presentation logic inside `mk*` translators in `component.py`.

2. **Name it in AbsBox style:**
   - Prefer `camelCase` function names consistent with `runYieldTable` / `flow_by_scenario`.
   - If exporting a legacy snake_case alias, follow `run_yield_table = runYieldTable`.

3. **Inputs/outputs:**
   - Accept already-run scenario maps (`dict` of results) and/or deal + assumption maps that call existing `API.runByScenarios` / pool scenario APIs.
   - Return `pandas.DataFrame` (or a small dict of frames), matching `runYieldTable` / `flow_by_scenario`.
   - Reuse `toolz.get_in` / existing readers (`readBondsCf`, pricing summary paths) — do not recompute IRR/WAL with a parallel formula unless wrapping engine fields.

4. **Validate user-facing scalars** with `validation.py` helpers (`vStr`, `vNum`, …). Raise `AbsboxError` for client misuse; use `RuntimeError(f"failed to match …")` only inside `mk*` pattern matches.

5. **Export** from `absbox/__init__.py` if it is part of the public surface.

6. **Tests** under `absbox/tests/`:
   - Mark `@pytest.mark.analytics`.
   - Prefer pure unit tests with synthetic dict/DataFrame fixtures (no proprietary tapes).
   - Use `closeTo` / `eqDataFrame`-style helpers for numerics when asserting values.
   - Only hit `tests/config.json` + `API` when the behavior truly requires the engine.

7. **Keep scope tiny:** one helper, clear docstring, no waterfall rewrite, no dependency upgrades.

## Provenance anchors

- Pattern: `absbox/local/analytics.py` (`runYieldTable`, `flow_by_scenario`)
- Export pattern: `absbox/__init__.py`
- Assumption/scenario shapes: `rules/domain-cashflow.md` + `local/component.py`
- Testing: `rules/testing.md` + `absbox/tests/regression/test_main.py` analytics marks
