# NDL-004 — Prose Organization and Editorial Revisions

Status: proposed
Priority: medium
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

## Out of scope

Versioning entire scene directories; versioning scene definitions, beats or heatmaps independently of Git; automated literary comparison or scoring; new editorial UIs; automatic selection of the best revision; automatic downstream regeneration; changes to journey architecture; new approval or provenance subsystems.

## Implementation approach

Read AGENTS.md and inspect the existing repository, skills, schemas and workflows before making changes. Identify affected components and establish the preimplementation validation and test baseline. Implement the minimum cohesive changes required end to end. Run migration, validation and automated tests. Verify existing prose content using content hashes before and after migration. Commit the completed implementation as a discrete work order.

## Completion report

Report files migrated; code, skills and workflows modified; commands introduced or changed; evidence of prose preservation and approval/provenance integrity; validation and test results relative to baseline; remaining issues or limitations; and commit SHA.

Do not mark NDL-004 complete until acceptance criteria have been evaluated.
