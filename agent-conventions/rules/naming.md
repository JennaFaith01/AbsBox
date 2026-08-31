# Naming conventions

## Rules

1. **Builder functions use `mk` + PascalCase domain noun:** `mkDeal`, `mkPool`, `mkAssumpPrepay`, `mkNonPerfAssumps`, `mkTag`. Prefer this over `create_*` / `build_*` for engine-bound structures.

2. **Client run methods use `run` + capability:** `runDeal`, `runByScenarios`, `runPool`, `runAsset`, `runPoolByScenarios`. Scenario variants include `ByScenarios` / combo naming already used on `API`.

3. **Cashflow readers use `read` + subject:** `readBondsCf`, `readPoolsCf`, `readFlowsByScenarios`, `Generic.read`.

4. **Enums for wire/protocol constants are PascalCase members** on `str`/`int` enums: `Endpoints.RunDeal`, `EnginePath.LOCAL`, `RunReqType.Single`.

5. **Assumption dict keys use market shorthand in English:** `CPR`, `CDR`, `PSA`, `Rate`, `Lag`, `CDRPadding`, `CPRPadding`. Nested performance tuples start with asset class labels: `"Mortgage"`, `"Loan"`, `"Lease"`, etc.

6. **Waterfall actions and collection rules are list/tag names in camelCase or PascalCase as already used:** e.g. `accrueAndPayInt`, `payPrin`, `CollectedInterest`, `CollectedPrepayment` — match existing spellings; do not invent synonyms.

7. **Bilingual keys are first-class.** User-facing deal dicts may accept English or Chinese keys via `getValWithKs` (e.g. `dates` / `日期`, `waterfall` / `现金流分配`). New optional keys should follow that dual-key pattern when extending deal intake.

8. **Legacy aliases may exist; prefer the documented modern name but keep aliases when already exported** (e.g. `run_yield_table = runYieldTable`).

9. **Test modules and fixtures:** benchmark deals as `testNN.py` / `testNN` variables; pytest markers match domain nouns (`pool`, `asset`, `waterfall`, `analytics`, …).

## Provenance

| Pattern | Sources |
|---------|---------|
| `mk*` builders | `absbox/local/component.py`, `absbox/deal.py` |
| `run*` / `Endpoints` | `absbox/client.py` |
| `read*` CF helpers | `absbox/local/cf.py`, `absbox/local/generic.py` |
| CPR/CDR/PSA keys | `mkAssumpPrepay` / `mkAssumpDefault` in `component.py` |
| Waterfall / collection names | `absbox/examples/baseCase.py`, `absbox/tests/benchmark/us/test01.py` |
| Dual-language keys | `absbox/deal.py` (`getValWithKs` lists); field maps in `absbox/local/base.py` |
| Alias export | `absbox/local/analytics.py` (`run_yield_table`) |
| Pytest markers | `pyproject.toml` `[tool.pytest.ini_options] markers` |
