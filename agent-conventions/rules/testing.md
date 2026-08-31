# Testing conventions

## Rules

1. **Primary test location is `absbox/tests/`** (also `docs/source/nbsample` for notebook regression). Configure via `pyproject.toml` / `setup.cfg` `testpaths`.

2. **Use pytest with project markers** to classify cases: `pool`, `asset`, `bond`, `waterfall`, `analytics`, `trigger`, `dates`, `formula`, `dontrun`, etc. Mark new tests with the closest existing marker.

3. **Synthetic deals only** — construct `Generic(...)` in Python (see `absbox/examples/` and `absbox/tests/benchmark/**`). No proprietary loan tapes.

4. **Numeric comparison helpers, not brittle full equality:** use patterns like `closeTo`, `listCloseTo`, `listCloseByAbs`, `eqDataFrame` from regression helpers; round or floor to a stated precision.

5. **Separate pure client logic from engine integration when possible.** Demo features should prefer unit tests that exercise helpers/validation without HTTP. Engine-backed tests use a fixture that loads `absbox/tests/config.json` (`test_server`) and `API(..., check=False, lang='english')`.

6. **Regression/benchmark layout:** region folders (`benchmark/us`, `benchmark/china`) hold deal modules; scenario JSON under `scenario/`; golden outputs under `out/` / `resp/` where used. Prefer extending this style over a one-off folder.

7. **CI expectation:** `.github/workflows/python-app.yml` installs the package, runs flake8 (E9/F63/F7/F82 as errors), then `python -m pytest`. New code should be import-clean under that flake8 select set.

8. **Assert domain invariants explicitly** (collection matches pool interest, CPR/CDR rate extraction, pricing IRR `closeTo` expected) — mirror existing `test_main.py` style rather than only snapshotting opaque blobs.

## Provenance

| Pattern | Sources |
|---------|---------|
| testpaths / markers | `pyproject.toml`, `setup.cfg` |
| Regression helpers + API fixture | `absbox/tests/regression/test_main.py` |
| Server config | `absbox/tests/config.json` |
| Synthetic `Generic` deals | `absbox/examples/baseCase.py`, `absbox/tests/benchmark/us/test01.py` |
| CPR/CDR/pricing assertions | `test_main.py` (`@pytest.mark.asset`, `analytics`) |
| CI | `.github/workflows/python-app.yml` |
| Deal/asset/pool fixtures | `absbox/tests/regression/{deals,assets,pool}.py` |
