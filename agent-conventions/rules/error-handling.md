# Error handling & validation

## Rules

1. **Use typed package exceptions for client/library failures:**
   - `AbsboxError` — local client/config/validation messaging (often with ❌ prefix in user-facing strings)
   - `VersionMismatch` — client vs engine minor-version mismatch
   - `EngineError` — bad/non-success engine HTTP body
   - `LibraryError` — library service errors  
   Do not raise bare `Exception` for these cases.

2. **Translator / pattern-match failures raise `RuntimeError` with `failed to match …` and the function name** (e.g. `failed to match {x}:mkAssumpPrepay`). New `mk*` match arms should keep that style so mis-shaped assumptions fail loudly.

3. **Deal intake uses `assert` for required sections** in `mkDeal` (dates, accounts, bonds, waterfall, collection). Optional sections use `defaultReturn`. Prefer explicit required-field checks over silent `None` propagation.

4. **Primitive validation helpers live in `validation.py`** and use the `schema` package: `vStr`, `vNum`, `vInt`, `vDate` (`YYYY-MM-DD`), `vCurve`, `vList`, etc. Call them inside builders when accepting user numbers/dates/curves.

5. **URL / language / env checks happen at `API` init:** invalid URL, missing `ABSBOX_SERVER`, invalid `lang`, connection failure → `AbsboxError`; version skew → `VersionMismatch` when `check=True`.

6. **`validation(deal)` currently returns a stub success** — do not assume deep deal-schema validation exists; if adding validation, extend that hook or builders with provenance-backed checks rather than a silent no-op.

7. **Tests may catch `AbsboxError`** for expected client failures; engine integration tests should surface assertion helpers’ messages (include expected vs actual in assert text).

## Provenance

| Pattern | Sources |
|---------|---------|
| Exception types | `absbox/exception.py` |
| `AbsboxError` / `VersionMismatch` usage | `absbox/client.py` (`__post_init__`, `PickApiFrom`) |
| `RuntimeError` match failures | `absbox/local/component.py` (`mkAssump*`, `mkAssumpType`, …); `absbox/local/interface.py` |
| `assert` required deal fields | `absbox/deal.py` (`mkDeal`) |
| `v*` schema helpers | `absbox/validation.py` |
| Stub `validation(deal)` | `absbox/validation.py` |
| Test import of `AbsboxError` | `absbox/tests/regression/test_main.py` |
