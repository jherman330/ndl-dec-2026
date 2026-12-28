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
- [ ] R01 Geography (in progress, batches 1–3 approved; remaining source coverage pending)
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

## R01 — Batch 1 — author approved (27 December 2026; implementation pending)

All paths below are relative to `domain/anvernish/world/`. Historical and current references point to the pinned snapshots above. Recommendations are not canon.

### R01-C-001 — Yigoryl's Canyon and Verdant Hollow
- Old: historical `geography.md` §§7–9, 17: Verdant Hollow is Sylvan's home deep in Elderwood; Yigoryl and grotto belong to Yigoryl's Canyon lower in mountains.
- New: current `verdant-hollow.md` opening, Geography, Sylvan's home, Grotto: Verdant Hollow is a 30–40 mile mountain-enclosed sanctuary containing Yigoryl, Sylvan's home and grotto; exact canyon name and route explicitly unresolved.
- Current foundation: `geography.md` §§7–9, 17 and `world.md` §5 retain older distinction.
- Recommendation: accept the new sanctuary as the encompassing region; retain Yigoryl's Canyon only as a named feature within it if author wants that name, otherwise retire the name. Exact relative position and route remain open.
- Owner: `verdant-hollow.md`; geographic index cross-reference in `geography.md`. Downstream: map labels, travel destinations; no scene edits.
- Decision: Approved: newer Verdant Hollow is the encompassing sanctuary and contains Yigoryl, Sylvan's home and grotto. Do not retain an independent canyon destination; exact status of the older canyon name (local feature or retired label) remains unspecified. No new placement or route invented.

### R01-A-001 — Sylvan's accumulated research
- Old: historical `geography.md` §7 and `bios/sylvan.md` Person/Study locks: centuries of journals, maps, observations, specimens, handwritten books and magical records.
- New: `verdant-hollow.md` Sylvan's home describes a modest residence with study space, but not the archive contents.
- Current foundation: current `geography.md` §7 and `bios/sylvan.md` retain the detail. Not a lost fact.
- Recommendation: preserve; explicitly reference the research collection from the sanctuary profile, with the biography as authoritative owner of her scholarly activities and collection. No new inventory or architecture required.
- Owner: `bios/sylvan.md`, reference from `verdant-hollow.md`. Downstream: possible context for later discovery scenes; no edits.
- Decision: Approved: keep both the new garden/residence and the historic journals, maps, specimens, observations and magical research; preserve the collection and reference it in the sanctuary profile.

### R01-A-002 — The White Crown
- Old: historical `geography.md` §§2, 11 identifies White Crown as high mountain country/high peaks; no exact boundary.
- New: `ashen-peaks.md` Terrain and climate describes high snowcapped peaks but does not name the White Crown.
- Current foundation: `geography.md` §§2, 11 still retains the name.
- Recommendation: preserve White Crown as a named high mountain area within the Ashen Peaks, without defining boundaries or moving the prison there.
- Owner: `ashen-peaks.md`; retain geographic index reference. Downstream: future map labels.
- Decision: Approved: newer Ashen Peaks profile stands; explicitly add the White Crown as the named high mountain area.

### R01-A-003 — Ashen Peaks terrain
- Old: historical `geography.md` §11 lists plateaus, volcanic formations and ruins alongside snow, valleys and caverns. Historical `world.md` §12 leaves placement of volcanic wreckage open.
- New: `ashen-peaks.md` Terrain and climate, Travel and infrastructure richly describes peaks, caves, valleys, and abandoned infrastructure, but not plateaus or volcanic formations explicitly.
- Current foundation: `geography.md` §11 still lists them.
- Recommendation: preserve compatible plateaus, volcanic formations and ancient ruins in the regional profile. Do not establish active volcanoes, the Fractured Plateau as a named location, or a causal connection to Nhaleth.
- Owner: `ashen-peaks.md`. Downstream: optional landscape details only.
- Decision: Approved: keep both new terrain and older plateaus, volcanic formations and ruins; no new causal history.

### R01-B-001 — Highmere population
- Old: historical `geography.md` §4 leaves city size and trade volume open.
- New: `highmere.md` opening locks approximately 50,000 inhabitants; exact population distribution open.
- Current foundation: `geography.md` §4 says approximately 50,000 then later says city size is open.
- Recommendation: retain 50,000 as approximate population; remove the stale open-size statement, keeping physical extent, district distribution and trade volume open to the extent unspecified.
- Owner: `highmere.md`; geographic index summary. Downstream: no prose changes.
- Decision: Approved: Highmere approximately 50,000 inhabitants; remove stale uncertainty about population.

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

## R01 — Batch 2 — author approved (27 December 2026; implementation pending)

### R01-B-002 — Sanctum's surviving dragon worship
- Old: historical `geography.md` §12: temple used to worship the dragon; people do not worship it anymore; entrance dilapidated and overgrown.
- New: current `sanctum-of-embers.md` opening/Architecture and `factions.md` Church of the Singular Path/Keepers of the First Flame: mainstream worship declined, a small surviving tradition occupies part of the vast complex.
- Current foundation correction: `geography.md` §12 already states that Keepers maintain dragon worship in relative isolation; the obsolete blanket claim persists in current `politics.md` Clear up #10. Geography is already substantially reconciled; clean the stale politics statement, not a nonexistent geography contradiction.
- Recommendation: new canon wins; worship survives among Keepers, mainstream society abandoned it. Retain dilapidated/overgrown entrance as compatible with largely empty complex, without implying the entire complex is unoccupied.
- Owner: religious tradition `factions.md`; site `sanctum-of-embers.md`; clean stale politics wording and retain geography summary. Downstream: setting continuity; no scene changes.
- Decision: Approved: Keepers preserve dragon worship; mainstream abandoned it. Retain dilapidated entrance compatible with partial occupancy.

### R01-C-002 — Alpine Lions and the prison
- Old: historical `geography.md` §§11,14, `bios/monsters/alpine-lions.md` Place/History: lions live at and guard the mountain-top cage.
- New: current `sanctum-of-embers.md` Alpine lions, `bios/monsters/alpine-lions.md` approved Sanctum relationship/Behavior: independent territorial allies; visit the temple freely; no command/formal obligation, established cage geography explicitly awaits reconciliation.
- Current foundation: `geography.md` §§11,14 and `bios/oruun.md` Place still state cage guardianship.
- Recommendation: preserve alpine lions' association with the prison region along with their newer temple friendship, but don't establish formal prison guard duty or change cage location until author settles their role.
- Owner: `bios/monsters/alpine-lions.md` and geographic references. Downstream: cage encounters and regional ecology.
- Decision: Approved, with correction to the recommendation: Alpine Lions are independent friends of the dragon Sanctum; they live in its surrounding mountain country, soar and hunt in the established active biosphere. They are not primarily guards of the temple, and remove the old claim that they live at or are assigned guardians of the prison. No change to prison location or any mandatory encounter.

### R01-C-003 — Ironreach road and travel duration
- Old: historical `geography.md` §§10,16–17: separate mining settlement, Stoneford–Ironreach travel 3–5 days, onward road toward Sanctum.
- New: `ironreach.md` History/Present day: abandoned after catastrophe about a century ago, Crown sealed roads.
- Current foundation: `geography.md` §§10,16–17 correctly marks abandonment and unsafe/unmaintained historical roads, but retains 3–5 day historical estimate in general table.
- Recommendation: keep road as historical infrastructure and historic/nominal 3–5 day benchmark only; present accessibility and travel duration remain open. No required visit.
- Owner: `geography.md` for routing, `ironreach.md` for site status. Downstream: maps and route planning.
- Decision: Approved: newer Ironreach canon wins. It was abandoned about a century ago and Crown sealed its roads. Do not present the old travel time as a current usable route; historical route references only if clearly identified as such.

### R01-C-004 — Stonehollow scale
- Old: historical `geography.md` §§2,10: mine and outpost; no fixed population.
- New: current `stonehollow.md` Settlement and economy: prosperous fortified community, working population estimate 1,800–2,500 subject to reconciling existing outpost depiction.
- Current foundation: `geography.md` §10 already adopts prosperous settlement but flags scale unresolved.
- Recommendation: treat expanded mining community as the canonical settlement and approve approximate population of 1,800–2,500 if author agrees; retain outpost as military presence within/associated with settlement, don't infer geography of its guard facility. Record downstream prose discrepancy for later review only.
- Owner: `stonehollow.md`; geography summary. Downstream: Act One setting/scale review; no edits now.
- Decision: Approved: adopt newer Stonehollow settlement and its approximate 1,800–2,500 population; retain military presence consistent with the newer profile. Record older prose/outpost depiction for downstream review.

### R01-B-003 — Underhollow naming
- Old: historical `geography.md` §2 place table says lower cave name waits for scenes; §§13 and related locks already name it Underhollow.
- New/current: current `geography.md` introduction, Clear up #6 and §13 explicitly lock Underhollow, while §2 table still says name waits.
- Recommendation: use Underhollow consistently for the lower cave / first confrontation location; keep distinct from the original cage at Hollow Mountain. No change to battle or prison mechanism.
- Owner: `geography.md`. Downstream: place-name consistency only.
- Decision: Approved: use Underhollow consistently for the lower cave, distinct from original prison.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| geography.md | §§2,10–14,16–17 | historical/current | R01 | partial | R01-B-002, C-002–004, B-003 |
| bios/monsters/alpine-lions.md | Place, History, approved Sanctum relationship and behavior | historical/current | R01/R05 | partial | R01-C-002 |
| bios/oruun.md | Place | current | R01/R07 | partial | R01-C-002 |
| factions.md | Church and Keepers | current | R01/R03 | partial | R01-B-002 |
| sanctum-of-embers.md | Opening, architecture, lions | current | R01/R06 | partial | R01-B-002, C-002 |
| ironreach.md | History, Present day | current | R01 | partial | R01-C-003 |
| stonehollow.md | Settlement and economy | current | R01/R02 | partial | R01-C-004 |

Implementation remains separate from author review; no canon changes in this decision-ledger commit.

## R01 — Batch 3 — author approved (27 December 2026; implementation pending)

### R01-C-005 — Elderwood extent
- Old: historical geography.md §§6,17 describes forest across northern Valdren and west/north of settled road.
- New: current elderwood.md Geography and scale establishes 600–800 miles north–south and 250–400 at widest; extends far south beyond Valdren into southern mountains, exact boundaries open.
- Current: geography.md §§6,17 still emphasizes only northern/western position.
- Recommendation: retain older local orientation as the northern frontier portion, not a limit on the whole forest. Adopt new vast extent including southern mountains; map boundaries remain open.
- Owner: elderwood.md; geography index/map. Downstream: map scale and journeys.
- Decision: Approved: adopt newer enormous Elderwood extent (600–800 miles north–south and 250–400 at widest); older north/west descriptions are local orientation only, not the forest's extent. Exact boundaries remain open.

### R01-B-004 — Geographic climate uncertainty
- Old: historical geography.md introduction/§20 says climates undecided.
- New: current ashen-peaks.md Terrain and climate establishes gray peaks, high snowcaps, cold winds and freezing nights, with ordinary mountain travel not generally in deep snow. Current elderwood.md Environments establishes varied local environments.
- Current: geography.md introduction/§20 still generalizes that climates are open.
- Recommendation: newer regional environmental/climate facts win; leave only unspecified regional climates and seasonal details open.
- Owner: ashen-peaks.md and elderwood.md, with geography summary. Downstream: weather consistency, no scene decisions.
- Decision: Approved: adopt newer regional climates and environments; leave unspecified climatic and seasonal details open.

### R01-C-006 — Travel time to Verdant Hollow
- Old: historical geography.md §§16–17 locks Highmere to Yigoryl's Canyon at 2–3 weeks; location lower in mountains.
- New: verdant-hollow.md Geography/Protection establishes vast mountain-enclosed basin, difficult to discover without guidance, and exact route/canyon relationship open. R01-C-001 approves new sanctuary.
- Current: geography.md §16 retains old timing and label.
- Recommendation: preserve 2–3 weeks as a provisional historical planning benchmark, not an established duration for the new sanctuary, until route and map are reconciled. Exact access requires Sylvan's guidance or another established means; no guaranteed discovery.
- Owner: geography.md for travel, verdant-hollow.md for access. Downstream: itinerary timing.
- Decision: Approved: use newer Verdant Hollow sanctuary geography and access constraints; supersede old 2–3 week travel estimate rather than carry it forward even provisionally. Duration and exact route remain open until mapped.

### R01-C-007 — Alderflow river
- Old: historical geography.md §§2,16–17 establishes Silverrun as main river rising in Ashen Peaks and running south.
- New: elderwood.md Named waters establishes Alderflow in northern forest, draining toward settled lowlands; its relation to Silverrun is explicitly unresolved. Current geography.md §16 confirms Silverrun runs through Highmere.
- Recommendation: keep both named rivers, but do not assume Alderflow is a tributary of Silverrun until map reconciliation; leave the exact confluence/outlet open. Silverrun continues through Highmere.
- Owner: elderwood.md for Alderflow, geography.md for hydrology/map. Downstream: map and trade route clarity.
- Decision: Approved: preserve Alderflow and Silverrun as distinct named rivers; keep their connection or outlet unresolved until mapping. Silverrun passes through Highmere.

### R01-C-008 — Windreach Plains in the geographic index
- Old: historical geography.md §§2,10 identifies Northwatch as northern outpost but gives little geography beyond it.
- New: windborne.md Geography and society gives extensive rolling plains immediately north of Northwatch, independent nomadic Windborne and seasonal trade stations.
- Current: geography.md §10 preserves this; §2 places table does not list Windreach Plains.
- Recommendation: new canon stands; add Windreach Plains to the main place index with reference to windborne.md, preserving Northwatch as the principal connection, not assuming plains are ruled by Valdren or defining exact borders.
- Owner: windborne.md; geography index. Downstream: map label and future regional context.
- Decision: Approved: add Windreach Plains to geography index and map backlog, retaining location north of Northwatch and Windborne independence; exact political boundaries remain open.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| geography.md | §§2,6,10,16–17,20 | historical/current | R01 | partial | R01-C-005–007, B-004, C-008 |
| elderwood.md | Geography and scale, Environments, Named waters | current | R01/R05 | partial | R01-C-005, B-004, C-007 |
| ashen-peaks.md | Terrain and climate | current | R01 | partial | R01-B-004 |
| verdant-hollow.md | Geography and Protection | current | R01 | partial | R01-C-006 |
| windborne.md | Geography and society, Economy | current | R01/R02 | partial | R01-C-008 |
| politics.md | Clear up #10 | current | R02/R03 | partial | R01-B-002 stale religious assertion |
