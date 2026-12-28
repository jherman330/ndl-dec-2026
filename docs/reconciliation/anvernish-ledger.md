# Anvernish canon reconciliation — working ledger

Noncanonical governance record. Do not ingest as fictional truth. No canonical files or downstream artifacts are changed by this record.

- Historical snapshot: `18e84a80d9425cea8522799014573f612644a7a8`
- Current comparison snapshot (verified main HEAD at branch creation): `333334f8a0f9ac0dd0895e9960409a55d448b2cf`
- Working branch: `canon-reconciliation`
- Method: three-way semantic comparison of historical foundations, approved new domain profiles, and current partially reconciled foundations. Approved newer specific facts win conflicts; compatible older facts survive; proposals remain proposals; uncertain facts are not invented. One authoritative home per substantive assertion. Five actionable findings per author review batch. Implementation requires author approval; no merge without authorization.
- IDs: pass-prefixed A (preserve/consolidate historical fact), B (conflict/stale assertion), C (ambiguous), D (already reconciled). Stable IDs persist.

## Checklist

- [x] P00 Method established
- [x] P01a Historical baseline identified and tree retrieved
- [x] P01b Current comparison snapshot pinned and tree retrieved
- [ ] P02 Inventory and source-section coverage complete
- [ ] R01 Geography (in progress, batch 1)
- [ ] R02 Government, society and economy (prior author review reported; verify evidence and all decisions)
- [ ] R03 Religion, factions and history
- [ ] R04 Magic
- [ ] R05 Ecology and creatures
- [ ] R06 Ancient locations
- [ ] R07 Primordial entities, antagonists and champions
- [ ] R08 Characters
- [ ] R09 Cross-domain consistency
- [ ] V01 Coverage verified
- [ ] M01 Author decisions complete
- [ ] M02 Approved migration
- [ ] V02 Independent validation
- [ ] V03 Downstream impacts recorded

## R01 — Batch 1, awaiting author review

All paths below are relative to `domain/anvernish/world/`. Historical and current references point to the pinned snapshots above. Recommendations are not canon.

### R01-C-001 — Yigoryl's Canyon and Verdant Hollow
- Old: historical `geography.md` §§7–9, 17: Verdant Hollow is Sylvan's home deep in Elderwood; Yigoryl and grotto belong to Yigoryl's Canyon lower in mountains.
- New: current `verdant-hollow.md` opening, Geography, Sylvan's home, Grotto: Verdant Hollow is a 30–40 mile mountain-enclosed sanctuary containing Yigoryl, Sylvan's home and grotto; exact canyon name and route explicitly unresolved.
- Current foundation: `geography.md` §§7–9, 17 and `world.md` §5 retain older distinction.
- Recommendation: accept the new sanctuary as the encompassing region; retain Yigoryl's Canyon only as a named feature within it if author wants that name, otherwise retire the name. Exact relative position and route remain open.
- Owner: `verdant-hollow.md`; geographic index cross-reference in `geography.md`. Downstream: map labels, travel destinations; no scene edits.
- Decision: pending.

### R01-A-001 — Sylvan's accumulated research
- Old: historical `geography.md` §7 and `bios/sylvan.md` Person/Study locks: centuries of journals, maps, observations, specimens, handwritten books and magical records.
- New: `verdant-hollow.md` Sylvan's home describes a modest residence with study space, but not the archive contents.
- Current foundation: current `geography.md` §7 and `bios/sylvan.md` retain the detail. Not a lost fact.
- Recommendation: preserve; explicitly reference the research collection from the sanctuary profile, with the biography as authoritative owner of her scholarly activities and collection. No new inventory or architecture required.
- Owner: `bios/sylvan.md`, reference from `verdant-hollow.md`. Downstream: possible context for later discovery scenes; no edits.
- Decision: pending.

### R01-A-002 — The White Crown
- Old: historical `geography.md` §§2, 11 identifies White Crown as high mountain country/high peaks; no exact boundary.
- New: `ashen-peaks.md` Terrain and climate describes high snowcapped peaks but does not name the White Crown.
- Current foundation: `geography.md` §§2, 11 still retains the name.
- Recommendation: preserve White Crown as a named high mountain area within the Ashen Peaks, without defining boundaries or moving the prison there.
- Owner: `ashen-peaks.md`; retain geographic index reference. Downstream: future map labels.
- Decision: pending.

### R01-A-003 — Ashen Peaks terrain
- Old: historical `geography.md` §11 lists plateaus, volcanic formations and ruins alongside snow, valleys and caverns. Historical `world.md` §12 leaves placement of volcanic wreckage open.
- New: `ashen-peaks.md` Terrain and climate, Travel and infrastructure richly describes peaks, caves, valleys, and abandoned infrastructure, but not plateaus or volcanic formations explicitly.
- Current foundation: `geography.md` §11 still lists them.
- Recommendation: preserve compatible plateaus, volcanic formations and ancient ruins in the regional profile. Do not establish active volcanoes, the Fractured Plateau as a named location, or a causal connection to Nhaleth.
- Owner: `ashen-peaks.md`. Downstream: optional landscape details only.
- Decision: pending.

### R01-B-001 — Highmere population
- Old: historical `geography.md` §4 leaves city size and trade volume open.
- New: `highmere.md` opening locks approximately 50,000 inhabitants; exact population distribution open.
- Current foundation: `geography.md` §4 says approximately 50,000 then later says city size is open.
- Recommendation: retain 50,000 as approximate population; remove the stale open-size statement, keeping physical extent, district distribution and trade volume open to the extent unspecified.
- Owner: `highmere.md`; geographic index summary. Downstream: no prose changes.
- Decision: pending (new population already author-locked; cleanup proposed).

## Coverage ledger (partial, not exhaustive)

| Source | Sections examined | Snapshot | Pass | Status | Findings/notes |
|---|---|---|---|---|---|
| geography.md | §§2,4,7–9,11,14,16–17 | historical/current | R01 | partial | R01 batch 1; further route and prison reconciliation pending |
| world.md | §§5,12 | historical/current | R01/R07 | partial | R01-C-001, R01-A-003; prison mechanism later |
| bios/sylvan.md | Person/Study and residence | historical/current | R01/R08 | partial | R01-A-001 |
| verdant-hollow.md | Geography, home, grotto | current | R01/R06 | partial | R01-C-001, R01-A-001 |
| ashen-peaks.md | Terrain and infrastructure | current | R01 | partial | R01-A-002, R01-A-003 |
| highmere.md | opening/population | current | R01/R02 | partial | R01-B-001 |
| ironreach.md | History, present day, open questions | current | R01/R02 | partial | Abandoned status already reflected in current geography; historical routes need assessment |
| sanctum-of-embers.md | architecture, inhabitants, lions | current | R01/R06 | partial | Further review needed; don't assume abandonment or religious status |
| Remaining historical/current files and raw decision logs | inventory from trees; content coverage not yet complete | both | R01–R09 | unreviewed | Assign to domain passes, distinguish archived drafts |

### Already-reconciled observations (not author review requests)
- R01-D-001: Ironreach's abandoned gem-mining history is reflected in current geography §§2,10,17; historical roads are explicitly not assumed safe or maintained. Remaining travel-time applicability is for a later batch.
- R01-D-002: Silverrun origin in Ashen Peaks and southward route through Highmere reflected in current geography §§2,16–17. Older trade role retained and expanded; eventual outlet remains open.
- R01-D-003: Historic travel-time table retained in current geography §16; need check applicability to changed locations, not silently change durations.

## Prior author decisions to recover
Author indicated in earlier conversation that R02 recommendations presented on laptop were accepted, with mundane specialist magic (e.g., some smiths/bakers) permitted and nonmagical people vastly more numerous. Screenshot shows Crown power limits, king, commerce and government recommendations; verify against pinned sources before applying. Do not infer decisions for unseen findings or claim R02 complete. This ledger makes no canon changes.
