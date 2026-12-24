# Prose organization and editorial revisions

Canonical scene prose lives at `domain/<world>/book1/scenes/<slug>/prose/prose.md`. Historical versions and alternative candidates live at `prose/revisions/prose-vN.md`. There is one canonical prose file per scene. Revision files are editorial material. They are available for explicit comparison and restoration, and they are excluded from automatic context, observation, worldstate, approval discovery, word counts, and later-scene generation.

Coherent scene snapshots remain under `revisions/<nnn>/`. Those snapshots preserve a scene card, beats, heatmap, prose, observation, and approvals together. They are not the editorial revision sequence.

## Preservation

`python -m ndl write-prose` archives the current canonical body before replacement. Archive names use the next unused `prose-vN` number and refuse to overwrite an existing revision. Candidate generation uses `write-prose --candidate` and does not change canonical prose.

## Comparison and restoration

`python -m ndl prose-revisions --scene <scene-id>` lists the canonical body and each editorial revision with content hashes. `python -m ndl promote-prose --scene <scene-id> --revision prose-vN` archives the current canonical body if it differs, then copies the selected revision to `prose/prose.md`. The selected revision file stays in place. Promotion does not approve the prose.

After promotion, observation, approval, and derived worldstate follow the existing lifecycle. Downstream scenes are identified if their continuity may be stale. They are not regenerated automatically.

## Skills

`write-scene` remains fresh generation and excludes previous prose. `revise-prose` treats selected existing prose as the manuscript, writes a separate candidate, and promotes only after the author authorizes a named version.

## Approval and provenance

Approval still hashes normalized prose content. Moving a file without changing its text does not change that hash. Current observation `prose_ref` values point at the canonical path. Historical observation files keep the path recorded at the time they were stored.

## Migration

`python -m ndl migrate-prose-layout` moves scene-root `prose.md` to `prose/prose.md`, moves `prose/history/NNN-prose.md` and scene-root `prose-vN.md` into `prose/revisions/`, and updates current observation path references. Content is copied byte for byte. Scenes without prose do not receive an empty canonical file.
