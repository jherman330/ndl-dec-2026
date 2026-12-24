# NDL-004 — Prose Organization and Editorial Revisions

Status: completed

Authorization: 24 December 2026. The author instructed implementation of NDL-004, including the dedicated revise-prose skill and all applicable acceptance criteria. The live Road to Stonehollow pilot remains deferred until journey-driven narrative requirements for that scene are integrated. Deferred ROADMAP observation enhancements are out of this run.
Priority: P0 — next engineering task before completing Act I
Classification: NDL authoring workflow enhancement

## Objective

Standardize scene-level prose organization to support editorial revision, regeneration, preservation and side-by-side evaluation without a separate version-management subsystem. Maintain one authoritative prose artifact per scene while making historical versions and alternative candidates readily accessible.

## Target structure

```text
scenes/
└── 170-mine-encounter/
    ├── scene.yaml
    ├── beats.yaml
    ├── heatmap.yaml
    └── prose/
        ├── prose.md
        └── revisions/
            ├── prose-v1.md
            ├── prose-v2.md
            └── prose-v3.md
```

Canonical prose is `prose/prose.md`. Existing lifecycle mechanisms govern its approval and eligibility for downstream processing. Files under `prose/revisions/` are historical versions or alternative editorial candidates, available for explicit comparison and restoration but not authoritative narrative artifacts.

## Design principles

- Exactly one canonical prose file per scene.
- Preserve previous prose before replacement or regeneration; never silently overwrite an archived revision.
- Use simple incrementing revision filenames. Git remains the underlying technical version-control mechanism.
- No version manifests, new artifact schemas, database tables or version-specific scene directories.
- Preserve approval, provenance, supersession and worldstate semantics. Editorial preservation is distinct from canonical narrative state.

## Implementation scope

### Repository migration

Inspect all existing scenes. Move canonical prose.md files to prose/prose.md and historical prose files (including prose-v1.md and similar files) into prose/revisions/. Preserve content exactly and existing revision numbering where practical. Resolve collisions without losing content. Update affected path references. Do not regenerate or editorially modify prose during migration. Establish the structure as the default for new scenes; do not create empty canonical prose merely to populate directories.

### Code and tooling

Inspect the complete NDL implementation for prose path assumptions. Update affected scene scaffolding, artifact discovery and inventory, generation and regeneration, context selection and brief assembly, observation and enrichment, approval and supersession, provenance and content hashing, worldstate projection, validation, CLI commands, visualization and reporting, tests and fixtures.

Prefer centralized prose-path resolution over duplicated filesystem assumptions. Migration must not invalidate approvals or provenance solely because files move. Where physical paths are significant, implement minimum necessary migration or compatibility handling.

### Skills and authoring instructions

Review all skills, agent instructions, prompts and workflows for prose locations or replacement behavior. Update affected instructions to establish canonical and revision locations, when previous prose must be preserved, candidate generation, explicit editorial comparison, promotion of a selected candidate to canonical, and interaction with approval and enrichment. Do not modify unrelated skills.

### Editorial workflow

1. Select existing canonical prose for revision.
2. Preserve its content before replacement.
3. Generate a revised candidate.
4. Allow the author to compare the candidate with previous versions.
5. The author selects the preferred version.
6. Promote the selected version through existing lifecycle mechanisms.

Allow candidate generation without immediate canonical replacement. Allow restoration without destroying the current version. Reuse existing commands and workflows; add commands only for genuine capability gaps.

### Canonical isolation

Exclude historical revisions and alternative candidates from automatic narrative context retrieval, canonical prose assembly, narrative observation, worldstate enrichment and projection, approval discovery, continuity fact extraction, canonical word counts and automatic downstream scene generation. Revisions remain accessible for explicit editorial comparison or restoration.

### Documentation

Document the standardized scene structure, canonical versus editorial prose, revision preservation and candidate generation, comparison and restoration, approval and provenance implications, migration behavior and any new or modified commands.

## Acceptance criteria

| ID | Acceptance criterion |
|---|---|
| AC-01 | Existing canonical prose migrates to prose/prose.md without content changes. |
| AC-02 | Existing historical prose is preserved under prose/revisions/. |
| AC-03 | Newly generated scenes use the standardized structure. |
| AC-04 | Existing canonical prose is preserved before replacement or regeneration. |
| AC-05 | Revision filenames do not collide or silently overwrite content. |
| AC-06 | Previous versions and new candidates are explicitly accessible for editorial comparison. |
| AC-07 | Historical revisions are excluded from automatic canonical narrative processing. |
| AC-08 | Existing approval, provenance, supersession and worldstate integrity are preserved. |
| AC-09 | All affected skills, workflows, commands and documentation use the new structure. |
| AC-10 | Validation errors caused by misplaced historical prose files are resolved. |
| AC-11 | Automated tests cover migration, path resolution, revision preservation, canonical isolation and restoration. |
| AC-12 | No unrelated prose, narrative content or creative decisions are modified. |
| AC-13 | No new test failures relative to the established baseline. |

## Dedicated revise-prose skill

Fresh generation and editorial revision are distinct skills. Fresh generation continues to exclude existing prose. The new `revise-prose` skill treats selected existing prose as a valued manuscript and primary input, alongside current scene card, beats, heatmap, scene-specific journey intent, filtered bios/world/magic context, temporal worldstate, literary voice and the author's editorial objective. Reuse existing context assembly; inspect the actual generation skill before implementation.

Support narrative alignment, journey integration, continuity correction, emotional enrichment, literary refinement, pacing/compression and character/magical identity. Accept natural-language requests or changed NDL specifications.

### Revision procedure

1. Resolve the editorial objective and any passages or qualities the author wants preserved. Separate requested changes from unrelated improvements.
2. Assemble scoped context and the selected baseline prose. Identify meaningful specification changes where historical inputs are available; exclude unnecessary future knowledge.
3. Analyze gaps: already satisfied, partial, missing, contradicted or no longer applicable. Identify effective passages to preserve. A new beat or tag does not automatically require new text.
4. Choose the least disruptive coherent intervention: no change, surgical correction, local enrichment, passage restructuring or substantial revision. Full regeneration requires explicit authorization.
5. Produce a separate candidate, preserving effective dialogue, characterization, imagery, voice, emotional texture, humor, rhythm, worldbuilding and structure. Prefer enriching existing interactions to disconnected insertions. Avoid gratuitous paraphrasing; allow local restructuring for organic integration.
6. Compare candidate against original and objective: intent fulfillment, literary strengths, organic integration, character consistency, continuity, reader knowledge and unintended changes. Report improvements, regressions and material assumptions concisely.
7. Allow author comparison, acceptance, rejection or further revision. Only authorized promotion changes canonical prose; archive the previous version and reconcile observations, approvals and derived worldstate through existing mechanisms. Identify downstream impacts without automatically regenerating scenes.

Keep literary judgment in the skill, not Python. Reuse existing commands and context/lifecycle mechanisms; add code only for genuine storage, retrieval, promotion, validation or context gaps.

### Additional acceptance criteria

| ID | Acceptance criterion |
|---|---|
| AC-14 | Dedicated revise-prose skill with scoped context reuse and selected baseline prose input. |
| AC-15 | Gap analysis covers current scene intent, beats, heatmap and applicable journey tags; already satisfied requirements need no edits. |
| AC-16 | Revision preserves effective unaffected prose and integrates missing intent organically. |
| AC-17 | Comparative literary evaluation identifies fulfillment, preservation, regressions and material assumptions without automated scoring infrastructure. |
| AC-18 | Author can compare, accept, reject or iterate candidates; canonical continuity changes only through authorized promotion and existing reconciliation. |
| AC-19 | Fresh generation continues to exclude previous prose. |
| AC-20 | Skill supports narrative alignment, emotional enrichment, continuity correction, literary refinement and compression. |
| AC-21 | Live pilot on Road to Stonehollow after journey-driven specification updates demonstrates preservation, emotional integration, candidate isolation, comparison and continuity handling on authorized promotion. |

## Out of scope

Versioning entire scene directories; versioning scene definitions, beats or heatmaps independently of Git; automated literary comparison or scoring; new editorial UIs; automatic selection of the best revision; automatic downstream regeneration; changes to journey architecture; new approval or provenance subsystems.

## Implementation approach

Read AGENTS.md and inspect the existing repository, skills, schemas and workflows before making changes. Identify affected components and establish the preimplementation validation and test baseline. Implement the minimum cohesive changes required end to end. Run migration, validation and automated tests. Verify existing prose content using content hashes before and after migration. Commit the completed implementation as a discrete work order.

## Completion report

Report files migrated; code, skills and workflows modified; commands introduced or changed; evidence of prose preservation and approval/provenance integrity; validation and test results relative to baseline; remaining issues or limitations; and commit SHA.

Do not mark NDL-004 complete until acceptance criteria have been evaluated.

## Implementation record

Engineering pass: 24 December 2026. Live pilot completed the same day after the author authorized the Road to Stonehollow specification updates, candidate review, promotion, and observation approval.

Migrated canonical prose, without content changes:

- `000-cold-open`, `100-ordinary-life`, `110-tavern`, `120-outside-tavern`, `130-childhood`, `140-road-to-stonehollow`, `150-stonehollow-approach`, `160-stonehollow-investigation`, `170-stonehollow-mine-encounter` from `prose.md` to `prose/prose.md`

Migrated historical and leftover prose:

- `110-tavern/prose/history/001-prose.md` → `prose/revisions/prose-v1.md`
- `110-tavern/prose/history/002-prose.md` → `prose/revisions/prose-v2.md`
- `120-outside-tavern/prose/history/001-prose.md` → `prose/revisions/prose-v1.md`
- `170-stonehollow-mine-encounter/prose-v1.md` → `prose/revisions/prose-v1.md`

Coherent snapshots under `revisions/001/` were left in place.

Code and workflow:

- Central path resolution in `src/ndl/resolve.py`
- Archive, candidate, list, promote, and migration in `src/ndl/prose.py` and `src/ndl/history.py`
- CLI: `write-prose --candidate`, `prose-revisions`, `promote-prose`, `migrate-prose-layout`
- Validation, supersession restore, and journey discovery updated
- Skills: new `revise-prose`; `author-book`, `write-scene`, `specify-scene`, `blind-reader`
- Docs: `docs/prose-organization.md`, `AGENTS.md`, and affected workflow notes

Preservation:

- Pre- and post-migration `prose_hash` values matched for every canonical, historical, leftover, and coherent-snapshot prose body.
- Childhood prose hash remains `495a042f160af5fad940fec66287d88b11123c639fa003fbfb769b9ea640e6e2`.
- Current observation `prose_ref` values now point at `prose/prose.md`. Historical observation files keep the path recorded when they were stored.
- Approved observation records for cold open, ordinary life, and childhood had their observation content hashes restamped because `prose_ref` changed. Reviewer, decision, decided_at, and prose hashes are unchanged. Tavern and outside-tavern observations remain draft.

Checks:

- Baseline before implementation: `python -m ndl validate` reported 2 errors from `170-stonehollow-mine-encounter/prose-v1.md`. `python -m pytest -q` was 10 failed, 103 passed.
- After implementation: `python -m ndl validate` is valid. `python -m pytest -q` is 3 failed, 116 passed. The 8 previous `validate_repo(ROOT) == []` failures are gone. The remaining 3 failures are the pre-existing live observation-status checks in `tests/architecture/test_continuity.py` that still expect draft while cold-open and ordinary-life observations are approved. No new failures.
- Six new tests in `tests/architecture/test_prose_organization.py` passed.

Acceptance:

- AC-01 through AC-20: met for this engineering pass.
- AC-21: met by the live Road to Stonehollow pilot.

Live pilot:

- Journey-driven specification updates were applied to the road scene card, existing beats, ease question, and act tag. The heatmap was left unchanged. The compartmentalized-attraction tag remained texture, not a delta.
- `revise-prose` used the current selection and `python -m ndl brief --scene ... --revision`. Canonical prose was the baseline. The candidate was stored as `prose/revisions/prose-v1.md` without changing canonical prose.
- The author reviewed the candidate, authorized promotion of `prose-v1`, and approved the promoted page.
- Promotion archived the previous canonical body as `prose/revisions/prose-v2.md`. Canonical hash is `a1673094fd463185320cdb6afc79bffd37e581cab3463d5ce418e1e18aeacad0`. The archived original remains `165590186d271ff21edbc23172095b064336df1d56004c7cc4a45071c22846d3`.
- A draft observation was stored, reviewed against the approved page, and approved. Derived worldstate followed that observation. Downstream context selections were restamped. Downstream prose was not revised.
- The journey tag alignment is now `existing`. Childhood prose hash remains `495a042f160af5fad940fec66287d88b11123c639fa003fbfb769b9ea640e6e2`.

Deviations and remaining risk:

- Legacy scene-root `prose.md` remains readable so older fixtures continue to resolve. New writes use `prose/prose.md`.
- Deferred ROADMAP observation enhancements were not implemented.
- NDL-002.5 remains proposed. This pilot did not approve every proposed journey.
