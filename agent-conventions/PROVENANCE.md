# PROVENANCE — AbsBox convention → source mapping

Authoritative index for Step 2 extractions. Every rule set below is grounded in repository files; we did not invent house style.

**Branch:** `workflow_demo`  
**Scope:** Python client + tests (deferred: notebooks tree depth, Hastructure Haskell).

---

## Deliverable index

| Artifact | Purpose |
|----------|---------|
| `ARCHITECTURE.md` | Module map and deal → engine → DataFrame flow |
| `rules/architecture.md` | Module boundaries |
| `rules/naming.md` | `mk*` / `run*` / assumption keys / bilingual keys |
| `rules/testing.md` | pytest layout, markers, synthetic fixtures, CI |
| `rules/error-handling.md` | Exceptions, asserts, `v*` helpers |
| `rules/domain-cashflow.md` | Waterfall, CPR/CDR, pricing, scenarios |

**Step 3 packaged (Hybrid C):** adoption `README.md`, `skills/add-analytics-metric.md`, install copies under `.cursor/rules/*.mdc`, and `.cursor/BUGBOT.md`.

---

## Rule → files (summary)

| Rule file | Primary evidence files |
|-----------|------------------------|
| architecture | `absbox/__init__.py`, `client.py`, `deal.py`, `local/generic.py`, `local/component.py`, `local/interface.py`, `local/cf.py`, `local/analytics.py`, `README.md` |
| naming | `local/component.py`, `client.py`, `local/cf.py`, `deal.py`, `local/base.py`, `local/analytics.py`, `examples/baseCase.py`, `pyproject.toml` |
| testing | `pyproject.toml`, `setup.cfg`, `tests/regression/test_main.py`, `tests/config.json`, `tests/benchmark/**`, `examples/baseCase.py`, `.github/workflows/python-app.yml` |
| error-handling | `exception.py`, `client.py`, `validation.py`, `deal.py`, `local/component.py`, `local/interface.py` |
| domain-cashflow | `examples/baseCase.py`, `local/component.py` (assumption match arms), `local/analytics.py`, `local/base.py`, `local/cf.py`, `validation.py`, `tests/regression/test_main.py`, `README.md` |

---

## Pattern cheat-sheet (cite in walkthrough)

| Observed pattern | Where it shows up |
|------------------|-------------------|
| Deal as `Generic` + list/map waterfall | `local/generic.py`, `examples/baseCase.py` |
| Dict deal via `mkDeal` + bilingual keys | `deal.py` |
| Engine wire format `{"tag","contents"}` | `local/interface.py` `mkTag` |
| CPR/CDR/PSA/Recovery dicts → tagged assumps | `component.py` `mkAssumpPrepay` / `mkAssumpDefault` / `mkAssumpRecovery` |
| `API` + version gate + run endpoints | `client.py` |
| Scenario yield table shortcut | `local/analytics.py` `runYieldTable` |
| `AbsboxError` / `VersionMismatch` / `EngineError` | `exception.py`, used in `client.py` |
| `closeTo` / marker’d regression tests | `tests/regression/test_main.py` |
| Apache-2.0 license file | `LICENSE` (note: classifier text in packaging files still says MIT — keep `LICENSE` intact) |

---

## Explicit non-sources (out of scope for these rules)

- Full `docs/` narrative and Chinese doc site content  
- `absbox/report_parser/`  
- Upstream Hastructure Haskell implementation details  
- Any proprietary mortgage tape formats
