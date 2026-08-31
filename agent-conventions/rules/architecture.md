# Architecture / module boundaries

## Rules

1. **Keep the client thin; engine owns cashflow math.** New Python code should build/validate deal & assumption structures, call `API` run methods, or post-process DataFrames — not reimplement amortization, waterfall payout, or pricing closed forms unless wrapping existing engine outputs.

2. **Put translators in `local/component.py` (or focused helpers), not in `client.py`.** Request assembly stays in `API`; structural translation uses `mk*` functions and `mkTag`.

3. **Deal objects are `Generic` dataclasses (or China variants); wire format is tagged JSON.** Serialize via `.json` / builders; deserialize engine responses via `Generic.read` / `readAeson` / `local.cf` readers — do not invent a parallel schema.

4. **Public API goes through `absbox/__init__.py` re-exports.** Prefer adding a small helper under `local/` and exporting it if it is part of the supported surface; avoid deep imports of private internals from user-facing examples when a public symbol exists.

5. **Sensitivity / what-if belongs in deal/assumption lens helpers** (`setDealsBy`, `prodDealsBy`, `setAssumpsBy`, `prodAssumpsBy`) or scenario maps passed to `runByScenarios` / `runPoolByScenarios` — not ad-hoc mutation of serialized JSON after the fact.

6. **Reporting and analytics are post-run layers.** Use `local/analytics.py`, `local/cf.py`, `report.py` for tables/exports; do not fold presentation into `mk*` translators.

7. **Do not expand demo scope into `docs/` notebooks, report parsers, or Haskell backend** unless the feature cannot be shown otherwise.

## Provenance

| Pattern | Sources |
|---------|---------|
| Package surface re-exports | `absbox/__init__.py` |
| HTTP client + endpoints | `absbox/client.py` (`API`, `Endpoints`, `RunReqType`) |
| Deal construction / lenses | `absbox/deal.py` |
| Deal dataclass + `.json` / `.read` | `absbox/local/generic.py` |
| `mk*` translators | `absbox/local/component.py` |
| Tagged JSON | `absbox/local/interface.py` (`mkTag`, `readAeson`) |
| CF readers / analytics | `absbox/local/cf.py`, `absbox/local/analytics.py` |
| Architecture narrative | `README.md` (wrapper + human-readable waterfall; private engine option) |
