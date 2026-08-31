# AbsBox agent conventions (shared library)

Portable **Hybrid Option C** package: canonical rules live here; Cursor installs copies under `.cursor/rules/*.mdc` so agents follow them while coding. Provenance is mandatory — every rule cites AbsBox source files.

## What this is for

A team can:

1. Extract implicit conventions from a real structured-finance codebase.
2. Keep a **reviewable source of truth** in-repo (`rules/` + `PROVENANCE.md`).
3. **Install** the same guidance into the editor agent (`.cursor/rules/`) and PR review (`.cursor/BUGBOT.md`).
4. Reuse the layout on an internal mortgage / RMBS / CLO codebase by swapping rule bodies and provenance paths.

## Layout

```text
agent-conventions/
  README.md                 # this file
  ARCHITECTURE.md           # short system map
  PROVENANCE.md             # rule → source files (authoritative)
  rules/                    # canonical markdown (edit here first)
    architecture.md
    naming.md
    testing.md
    error-handling.md
    domain-cashflow.md
  skills/                   # optional playbooks
    add-analytics-metric.md

.cursor/rules/*.mdc         # installed copies + frontmatter (agent loads these)
.cursor/BUGBOT.md           # PR review checklist (Bugbot does not load .mdc rules)
```

## How a team adopts this

1. **Copy or submodule** `agent-conventions/` into the target repo (or publish as an internal package and sync on release).
2. **Edit rules** only under `agent-conventions/rules/`; update `PROVENANCE.md` when citing new files.
3. **Install for Cursor:** copy each rule into `.cursor/rules/<name>.mdc` with YAML frontmatter (`description`, `globs`, `alwaysApply`). Keep body in sync with the canonical `.md` file.
4. **Install for Bugbot:** maintain `.cursor/BUGBOT.md` (and/or dashboard rules) — Bugbot does **not** read `.cursor/rules/*.mdc`.
5. **Optional skills:** drop playbooks under `skills/` (or `.cursor/skills/`) for repeatable tasks such as adding an analytics helper.
6. **On an internal book:** replace AbsBox paths with your modules; keep the same categories (architecture, naming, testing, errors, domain).

## Sync checklist (after editing rules)

- [ ] Update `agent-conventions/rules/*.md`
- [ ] Refresh matching `.cursor/rules/*.mdc` bodies
- [ ] Adjust `PROVENANCE.md` if sources changed
- [ ] Align `.cursor/BUGBOT.md` bullets with any review-critical changes

## Design choices (this demo)

| Choice | Why |
|--------|-----|
| Canonical markdown in `agent-conventions/` | Reviewable in PRs; not locked to one IDE |
| `.mdc` install copies | Cursor agent actually applies globs/alwaysApply |
| Separate `BUGBOT.md` | Automated PR review uses a different load path |
| Provenance tables in every rule | CTO narrative: extracted, not invented |

## License note

AbsBox is Apache-2.0 (`LICENSE`). Keep license notices intact when forking or redistributing.
