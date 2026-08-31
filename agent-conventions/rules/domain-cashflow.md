# Domain idioms — cashflow, waterfall, assumptions

## Rules

1. **Waterfalls are data, not code:** stage → list of action lists, e.g. `{"amortizing": [["accrueAndPayInt", account, bonds], ["payPrin", …], …]}`. Extend by adding actions consistent with existing tags; do not encode waterfall logic as Python control flow in library code.

2. **Collection rules map pool cash types into accounts:** lists like `["CollectedInterest", "acc01"]`, `CollectedPrincipal`, `CollectedPrepayment`, `CollectedRecoveries`. Keep account names aligned with the deal’s accounts tuple.

3. **Pool assets are tagged tuples:** e.g. `["Mortgage", {origin…}, {current…}]` inside `{'assets': [...]}`. Support other asset classes already in `mkAsset` / `mkAssetUnion` (`AdjustRateMortgage`, `Loan`, `Lease`, …) using the same shape.

4. **Performance assumptions are nested tuples + dicts, then tagged for the engine:**
   - Level: `("Pool", performing, delinq, defaulted)` via `mkAssumpType`
   - Mortgage performing: `("Mortgage", defaultAssump, prepayAssump, recoveryAssump, extraStress)`
   - Prepay: `{"CPR": rate}`, vector/`CPRPadding`, `{"PSA": …}`
   - Default: `{"CDR": rate}` (and vector/padding/by-term variants)
   - Recovery: `{"Rate": r, "Lag": n}` (or timing/by-days variants)

5. **Non-performance / run assumptions are a list of tagged tuples** processed by `mkNonPerfAssumps`: `("pricing", …)`, `("interest", …)`, `("inspect", …)`, `("callWhen", …)`, etc. Pricing IRR examples use structures like `{"IRR": {"B": ("holding", [...], …)}}`.

6. **Dates use ISO strings `YYYY-MM-DD`** and deal date maps with keys such as `cutoff`, `closing`, `firstPay`, `payFreq`, `poolFreq`, `stated`. Frequencies use engine vocabulary (`Monthly`, `MonthEnd`, `DayOfMonth`, …).

7. **Scenario analysis is a dict of named assumption sets** passed into `runByScenarios` / pool scenario APIs; helpers like `runYieldTable` and `flow_by_scenario` concat per-scenario pricing or flows into DataFrames.

8. **Metrics come from engine outputs / pandas**, not parallel calculators: bond columns (`balance`, `interest`, `principal`, `rate`, `cash`, …), pool columns (`Balance`, `Prepayment`, `Default`, `Recovery`, …), pricing summary fields such as `IRR`. Bilingual column maps live in `local/base.py`.

9. **Synthetic balances and rates in fixtures are fine for demos** (small mortgages, two-tranche A/B sequential+equity) — mirror `examples/baseCase.py` scale, not production tapes.

## Provenance

| Pattern | Sources |
|---------|---------|
| Waterfall + collection as lists | `absbox/examples/baseCase.py`; `README.md` (“lists and maps”) |
| Mortgage asset shape | `examples/baseCase.py`; `tests/benchmark/us/test01.py` |
| CPR/CDR/recovery match arms | `component.py` (`mkAssumpPrepay`, `mkAssumpDefault`, `mkAssumpRecovery`, `mkPerfAssumption`) |
| Pool vs by-index assumptions | `component.py` (`mkAssumpType`) |
| Pricing / non-perf tags | `component.py` (`mkNonPerfAssumps`); IRR usage in `tests/regression/test_main.py` |
| Yield / scenario helpers | `absbox/local/analytics.py` |
| Bond/pool field names | `absbox/local/base.py`; readers in `local/cf.py` / `generic.py` |
| Date validation regex | `absbox/validation.py` (`dateStr`) |
