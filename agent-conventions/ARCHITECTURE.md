# AbsBox architecture notes (Step 2)

Short map of the Python client used for this demo. Backend cashflow engine is remote (Hastructure); prefer client-side / offline-testable work for demo features.

## Top-level layout

| Path | Role |
|------|------|
| `absbox/` | Installable Python package (public API) |
| `absbox/local/` | Deal builders, assumption translators, cashflow readers, analytics helpers |
| `absbox/examples/` | Synthetic deal fixtures (`Generic` instances) |
| `absbox/tests/` | pytest suite; regression + region benchmarks |
| `docs/` | Sphinx / notebooks (deferred for demo feature work) |
| `pyproject.toml` / `setup.cfg` | Packaging; Python `>=3.10`; pytest config + markers |
| `.github/workflows/` | CI: flake8 (syntax/undefined) + `pytest` |

License on disk: **Apache-2.0** (`LICENSE`). Keep notices intact.

## Module map (Python client)

```
User deal dict / Generic dataclass
        │
        ▼
deal.mkDeal / Generic.json     ──► component.mk* builders ──► interface.mkTag (Aeson JSON)
        │
        ▼
client.API.run*                ──► HTTP → engine (Endpoints: runDeal, runPool, …)
        │
        ▼
Generic.read / local.cf.read*  ──► pandas DataFrames (bonds, pool, accounts, …)
        │
        ▼
local.analytics / report       ──► yield tables, scenario frames, Excel/HTML
```

| Module | Responsibility |
|--------|----------------|
| `absbox/__init__.py` | Re-exports public surface: `API`, `Generic`, `mkDeal`, readers, analytics |
| `absbox/client.py` | `API` dataclass; request build; version check; `runDeal` / `runByScenarios` / `runPool` / `runAsset` |
| `absbox/deal.py` | Dict → `Generic`; lens-based deal/assumption sensitivity (`setDealsBy`, `prodAssumpsBy`) |
| `absbox/local/generic.py` | Core deal dataclass; `.json` serialization; response → DataFrames |
| `absbox/local/component.py` | Large `mk*` translator layer (assets, waterfall, CPR/CDR, pricing, …) |
| `absbox/local/interface.py` | `mkTag` / `readAeson` — tagged JSON shape for the Haskell engine |
| `absbox/local/cf.py` | Cashflow DataFrame helpers (`readBondsCf`, scenario readers) |
| `absbox/local/analytics.py` | Thin scenario/pricing shortcuts (`runYieldTable`, `flow_by_scenario`) |
| `absbox/local/base.py` | Bilingual field maps, formula/status vocabularies |
| `absbox/validation.py` | `schema`-based primitives (`vNum`, `vDate`, `vCurve`, …) |
| `absbox/exception.py` | `AbsboxError`, `VersionMismatch`, `EngineError`, `LibraryError` |

## Data flow (deal → metrics)

1. **Model** — Build a `Generic` (or `mkDeal(dict)`): dates, pool assets, accounts, bonds, fees, waterfall (lists of actions), collection rules.
2. **Translate** — `Generic.json` calls `mkDate` / `mkPoolType` / `mkWaterfall` / … and wraps with `mkTag` for the engine.
3. **Assume** — Pool performance as nested tuples/dicts, e.g. `("Pool", ("Mortgage", {"CDR": …}, {"CPR": …}, {"Rate": …, "Lag": …}, None), …)`; non-perf via list of tags like `("pricing", …)`.
4. **Run** — `API` POSTs JSON to engine endpoints; optional `read=True` parses responses into DataFrames.
5. **Analyze** — Bond/pool flows, IRR/pricing summary, multi-scenario concat via analytics helpers.

## Client vs engine boundary

- **In scope for demo Python feature:** builders, validation, analytics wrappers, DataFrame utilities, synthetic fixtures, unit tests that do not need a live engine.
- **Out of scope / avoid for demo:** rewriting waterfall engine, Hastructure Haskell, features that only work with production engine access and no local fallback.
- Integration/regression tests often hit `absbox/tests/config.json` → `test_server` (e.g. public dev API).

## Suggested Step 4 feature shapes (from this map)

Fits existing patterns and stays offline-testable where possible:

1. Small analytics helper (scenario comparison / sensitivity summary) next to `local/analytics.py`.
2. Validation improvement using `validation.py` + existing `RuntimeError` / `AbsboxError` patterns.
3. Documented CPR/stress assumption utility with synthetic fixtures only.
