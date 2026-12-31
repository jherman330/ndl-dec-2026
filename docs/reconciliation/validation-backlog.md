# Book One validation backlog

At 0216e34, `python -m ndl validate` returned 24 errors. Paths below are relative to `domain/anvernish/`. R07 owns the open items. R08 must verify closure against the original diagnostics. A clean validator result alone cannot establish author approval.

## V01–V21 · Missing YAML front matter · open

Each row represents one diagnostic. For V01–V07, decide which documents are reference material before assigning artifact identities. Keep candidate plans and raw ideas out of authoritative context. For V08–V21, check identity, schema, catalog registration and actual retrieval in the generated brief.

| ID | Class | File |
|---|---|---|
| V01 | Feedback | `book1/feedback/act-1-inkshift-2026-12-26.md` |
| V02 | Candidate input | `book1/spine/candidates/seed.md` |
| V03 | Candidate | `book1/spine/candidates/spine-v2.md` |
| V04 | Design | `book1/spine/narrative-design-brief.md` |
| V05 | Raw idea | `raw/narrative-ideas/ashen-peaks-journey.md` |
| V06 | Raw idea | `raw/narrative-ideas/sanctum-ancient-weave-discovery.md` |
| V07 | Raw idea | `raw/narrative-ideas/sanctum-courtyard-and-archive.md` |
| V08 | World | `world/ashen-peaks-ecology.md` |
| V09 | World | `world/ashen-peaks.md` |
| V10 | World | `world/elderwood.md` |
| V11 | World | `world/elves-and-dwarves.md` |
| V12 | World | `world/factions.md` |
| V13 | World | `world/highmere.md` |
| V14 | World | `world/ironreach.md` |
| V15 | World | `world/sanctum-of-embers.md` |
| V16 | World | `world/stonehollow.md` |
| V17 | World | `world/timberfall.md` |
| V18 | World | `world/valdren-government.md` |
| V19 | World | `world/veiled-accord.md` |
| V20 | World | `world/verdant-hollow.md` |
| V21 | World | `world/windborne.md` |

## V22 · Act membership · resolved by S06

`book1/scenes/135-failing-weave` declared Act One but was absent from its list. The written row was restored. Following decision 0053 it sits between The First Day Out and Road to Stonehollow.

## V25–V26 · Additional raw narrative ideas without front matter · open

The 31 December opening review found 25 open diagnostics across V01–V21 and V23–V26. Both additional files predate the F3–F5 changes. Classify them with the other raw ideas before deciding how to handle their metadata.

| ID | Class | File |
|---|---|---|
| V25 | Raw idea | `raw/narrative-ideas/cold-open-reader-orientation.md` |
| V26 | Raw idea | `raw/narrative-ideas/panther-abnormal-behavior-aftermath.md` |

## V23–V24 · Panther continuity · open

Both diagnostics concern `book1/scenes/190-panther-encounter/observation.yaml`.

- **V23.** The observation and both approval records identify prose hash `b78aa7ba85524c6714d75d9002397831defb60ba4f09e568e5f49fba1489c907`, matching archived `prose/revisions/prose-v14.md`. Canonical prose hashes to `34db7dfd2b72a9a44fa8654d3773fdaa11dc9bcd1ea2d8c10638ea82e89b33ba`. Commit c370e66 describes a later promotion. Neither stored approval authenticates this body.
- **V24.** Evidence at `events/7/evidence/0` for `panther-climbs-and-returns` cannot be found in canonical prose. Review the action, evidence and any downstream consequences against the promoted text.

Preserve both historical approvals and the original observation. Verify the exact approved revision with the author before recording any new approval. Reobserve the applicable text, review its consequences separately and derive state from the reviewed observation. Do not repair this by substituting a hash or editing the quotation in place.
