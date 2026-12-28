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
- [ ] R02 Government, society and economy (prior visible approvals recovered; batch 1 approved; remaining coverage pending)
- [ ] R03 Religion, factions and history (batch 1 approved; coverage pending)
- [ ] R04 Magic (batch 1 approved; coverage pending)
- [ ] R05 Ecology and creatures (batches 1–2 approved; coverage pending)
- [ ] R06 Ancient locations (batch 1 approved; coverage pending)
- [ ] R07 Primordial entities, antagonists and champions (batches 1–2 approved; coverage verification pending)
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

## R02 — Previously approved laptop findings (recovered)

Source evidence checked against pinned historical/current snapshots; author's earlier blanket approval represented in prior conversation and visible screenshot. Only visible/confirmed items are recovered here; no unseen decisions inferred.

- R02-A-001 — Limits of Crown power. Historical politics.md §§5–6 proposes limited authority deep in wilderness, conventional army capable of defeating organized raiders but poorly equipped against Sylvan or Nhaleth. Current valdren-government.md Military and Political tension establishes distinct forces, frontier limitations and independent allies; extraordinary personal power asymmetry not explicit. **Decision: Approved (previous laptop review): preserve distinction between political/military authority and extraordinary magical power.** Owner: valdren-government.md.
- R02-B-001 — The king. Historical politics.md Clear up #1 and §5 proposes Aldric IV; current valdren-government.md House Valemont locks Edric and Isolde; current politics.md has precedence notice but obsolete proposal body. **Decision: Approved (previous laptop review): newer monarchy wins; remove outdated proposal from active canon.** Owner: valdren-government.md.
- R02-B-002 — Guilds and commerce. Historical politics.md §§5,12 and world.md §9 leave guilds undeveloped; current factions.md Grand Federation of Guilds/Argent Consortium and current geography.md §16 establish guilds and river trade. Current world.md §9 and politics.md §§5,12 retain obsolete uncertainty. **Decision: Approved (previous laptop review): newer institutions and commerce win; preserve actually unresolved currency and route details.** Owner: factions.md, geography.md, settlement profiles.
- R02-B-003 — Government. Historical politics.md §§1,5–6,13 and world.md §8 leave ruler/institutions largely open; current valdren-government.md locks 680-year monarchy, royal council, courts, taxes, regional autonomy and distinct forces. Current politics.md still contains superseded proposals despite precedence notice. **Decision: Approved (previous laptop review): newer government wins.** Owner: valdren-government.md.
- R02-B-004 — Everyday trade magic. Historical world.md §7 leaves commonness and instruction open; current valdren-government.md Magic and government establishes accepted single-dimensional weaving in industry, agriculture, medicine, scholarship and military; stonehollow.md Industrial weavers and highmere.md Medicine/commerce establish examples. **Decision: Approved (previous explicit author clarification): magic is part of normal life, not every aspect; some ordinary tradespeople (e.g., smiths or bakers) use relevant magic; nonmagical people vastly outnumber weavers. No new dimensions or specific unapproved effects.** Owner: magic-system.md for prevalence/limits, world.md for social summary, domain profiles for specific professions.

## R02 — Batch 1 — author approved (27 December 2026; implementation pending)

### R02-C-001 — Army size
- Old: historical politics.md §6 proposes 12,000 professional soldiers with a detailed force breakdown and war mobilization.
- New: valdren-government.md Military and expanded leadership establishes branches, commanders and regional forces. Current politics.md precedence explicitly leaves army size open.
- Recommendation: keep newer organization and leave numerical strength undecided; retain 12,000 only as a historical planning proposal, not canon.
- Owner: valdren-government.md. Downstream: avoid implying fixed army strength.
- Decision: Approved: keep newer military organization; numerical force strength remains undecided. 12,000 is only a historical proposal.

### R02-C-002 — Royal Watch responsibilities
- Old: historical politics.md §2/clear up #2 describes military Watch, patrols, Kimmi as captain; Kaelin rank and file.
- New: current valdren-government.md Military divides Royal Guard, Royal Watch (law enforcement, investigations, patrols and citizen protection), Royal Army (campaigns/defense), local guards and militia.
- Current: politics.md §2 retains terminology military watch; newer model more specific.
- Recommendation: preserve the Watch as an armed uniformed protective force, not identical to the standing Royal Army; its patrol and law-enforcement functions coexist with frontier deployments such as Kimmi's. No change to roles.
- Owner: valdren-government.md; politics.md summary and existing bios. Downstream: Watch scenes.
- Decision: Approved: Royal Watch combines armed protective/patrol and frontier deployment functions with law enforcement, distinct from Royal Army.

### R02-C-003 — Highmere Watch command
- Old: historical politics.md §2 and existing bios establish Commander Aldric Venn as local Watch leader and Kimmi's immediate superior.
- New: current valdren-government.md expanded roster establishes Marshal Brennar Locke as Royal Watch commander, Captain Mara Wren as Highmere Watch captain, explicitly retaining Venn and leaving command boundaries open.
- Recommendation: retain all existing roles without inventing reporting lines between Wren and Venn; Venn remains Kimmi's commander. Exact division of city duties can be developed when necessary.
- Owner: valdren-government.md and individual biographies. Downstream: mission orders; no scene edits.
- Decision: Approved: keep all current Watch leaders, including Venn as Kimmi's immediate superior; division of Wren/Venn responsibilities remains open.

### R02-A-002 — Accord's restraint and historical records
- Old: historical politics.md §4 proposes observation before intervention, records of exceptional weavers, intervention when credible threat emerges. It states no authority over Sylvan; whether it keeps specific records about her is proposed.
- New: veiled-accord.md opening and named Keeper of Records Sera Whitethorn establish multi-weaver monitoring, archive of history/magical knowledge, practical frontier defense; no explicit authority over Sylvan or observation protocol.
- Recommendation: retain the compatible monitoring/credible threat approach and no formal authority over Sylvan. General historical records of exceptional weavers fit its mandate; leave specific Sylvan records undecided rather than inventing a dossier.
- Owner: veiled-accord.md. Downstream: Nysera's mission characterization, not changed.
- Decision: Approved with author clarification: the Accord's primary purpose is monitoring multi-weavers and other extraordinary matters of note/threats; multi-weavers are a central concern. Preserve observation, recordkeeping and credible-threat intervention; frontier and Varkesh defense are additional responsibilities, not a replacement for the core mandate. No formal authority over Sylvan; specific records about her remain open.

### R02-B-005 — Hall of Threads versus Circle of Weavers
- Old: historical politics.md §3 and geography.md §5 say no single-thread school; proposed Circle of Weavers with 300 affiliates and Archweaver Theron never locked.
- New: highmere.md Medicine, scholarship and magic establishes Hall of Threads teaching single-dimensional weaving under Magister Arwen Dacre. Current politics.md precedence says Circle not established, historic multi-weaver school remains destroyed, but §3 still says no school.
- Recommendation: newer Hall of Threads stands; distinguish its single-dimensional study/training from destroyed historical multi-weaver teaching institutions. Drop unapproved Circle/300-member proposal from active canon. No mandatory Kaelin visit or restored multi-weaving curriculum.
- Owner: highmere.md, magic-system.md for limits, politics/geography summaries. Downstream: R04 overlaps; do not ask twice.
- Decision: Approved: newer Hall of Threads stands, teaches single-dimensional weaving; unapproved Circle proposal removed from active canon; historic multi-weaver school remains destroyed.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| politics.md | precedence; Clear up #1–4; §§1–6,12–13 | historical/current | R02 | partial | R02-A-001–002, B-001–005, C-001–003 |
| world.md | §§7–9 and Government/Factions addendum | historical/current | R02 | partial | R02-B-002–004 |
| valdren-government.md | monarchy, institutions, military, economy, magic, expanded roster | current | R02 | partial | R02-A-001, B-001–004, C-001–003 |
| factions.md | Federation, Consortium | current | R02 | partial | R02-B-002 |
| veiled-accord.md | mandate, roster, open development | current | R02/R03 | partial | R02-A-002 |
| highmere.md | Medicine, scholarship and magic | current | R02/R04 | partial | R02-B-004–005 |
| geography.md | §5, §16 | historical/current | R02/R04 | partial | R02-B-002, B-005 |

R01 remains open for full source/map coverage and cross-domain review. No source files migrated in this commit.

## R03 — Religion, factions and history: Batch 1 — author approved (27 December 2026; implementation pending)

### R03-A-001 — Diversity of belief
- Old: historical world.md §11 allows differing local beliefs, nature worship and weaving-as-craft; which theology is true and existence of conventional gods apart from ancient powers are open.
- New: current factions.md Church of the Singular Path and Keepers of the First Flame establish prominent Valdren traditions, internal dissent and historical transition; no claim of universal adherence.
- Current: world.md §11 retains theological uncertainty.
- Recommendation: keep newer named institutions and preserve pluralism across towns and peoples; no claim that other gods exist or that a single church represents all Avernesh.
- Owner: world.md (world-level belief boundary), factions.md (institutional doctrines). Downstream: religious characterization.
- Decision: Approved with clarification: preserve diverse beliefs across communities/peoples, with Church of the Singular Path the dominant religious institution in Valdren. Keepers retain minority dragon-worship tradition. No claim of universal adherence or objectively confirmed theology.

### R03-A-002 — Clergy and magical ability
- Old: historical politics.md §7 explicitly states religious office does not grant weaving, clerics can be weavers, no separate divine magic system; belief may be partly right or wrong.
- New: factions.md establishes a Vitality-weaving charity administrator and a Power-weaving Keeper, with no new mechanism. Church doctrine is explicitly not literal mechanics.
- Current: politics.md §7 preserves this older detail within a stale proposed-clergy section.
- Recommendation: retain the distinction; clergy can weave under normal rules, religion neither grants nor automatically excludes magic, no separate divine magic system. Preserve it while removing superseded clergy proposals.
- Owner: magic-system.md for mechanism; factions.md for examples.
- Decision: Approved: all magic follows the threadweaving system; religious office grants no separate power. Clerics can be weavers under ordinary rules.

### R03-C-001 — Duration of Nhaleth's historical terror
- Old: historical world.md §12 and bios/aldemar.md §3 describe decades of terror before imprisonment.
- New: current factions.md opening, magic-system.md historical decline, and bios/aldemar.md chronology lock place catastrophe and imprisonment approximately 350 years before Book One; exact sequence and dates open.
- Current: world.md §12 and aldemar.md §3 retain decades language.
- Recommendation: retain prolonged terror over decades as compatible with approximate historical epoch, avoid treating 350 years as exact date for every event. Exact onset, attack on Sanctum, and imprisonment dates remain open.
- Owner: world.md historical overview; bios/aldemar.md and bios/monsters/nhaleth.md for individual chronology. Downstream: chronology checks.
- Decision: Approved: decades of Nhaleth's terror culminating in imprisonment approximately 350 years before Book One; exact sequence and dates remain open.

### R03-C-002 — Historical mage school and the Sanctum
- Old: historical world.md §§4,11 and magic-system.md §§9,20 establish destruction of mage school, without developed institutional identity.
- New: current magic-system.md Historical decline names Sanctum as a major teaching center attacked by Nhaleth and explicitly leaves whether mage school was the Sanctum or separate open; current sanctum-of-embers.md establishes surviving diminished complex.
- Recommendation: preserve loss of multi-weaving instruction, establish Sanctum as one known historical teaching center, but leave whether the referenced destroyed school was identical or separate open unless author wants to settle it. No additional surviving school established.
- Owner: magic-system.md for teaching history; sanctum-of-embers.md for location. Downstream: referents in historical exposition.
- Decision: Approved with author resolution: the historical multi-weaving school was the Sanctum of Embers itself; it was the only multi-weaving teaching institution in the established setting, not a separate school. The complex still exists with a small surviving community as established in newer canon; its multi-weaving instruction was destroyed/lost, no present active multi-weaving teaching established. Do not infer claims about wholly undefined overseas traditions.

### R03-A-003 — Physical scars of the historical conflict
- Old: historical world.md §12 states bloody fighting tore giant rifts and leaves volcanic wreckage placement for later.
- New: current factions.md and magic-system.md describe historical catastrophe, deaths and collapse of multi-weaving practice but do not establish particular physical scars or causes.
- Current: world.md §12 retains statement.
- Recommendation: preserve that conflict left enormous physical scars, including rifts in the land; leave exact locations, volcanic connections and current appearance open. Do not conflate those scars with Aldemar's dimensional rift or the failing prison crack.
- Owner: world.md history; geography/region profiles only when author identifies locations. Downstream: optional historical landscape context.
- Decision: Approved: keep the extensively developed newer catastrophe history and add compatible physical scars in the landscape; exact locations and volcanic connections remain open.

### Already-settled historical facts (no repeat approval)
- R03-D-001: Approximate 350-year epoch explicitly approved in current factions.md, magic-system.md and bios/aldemar.md; supersedes earlier 200-year estimate. Exact chronology open.
- R03-D-002: Keepers preserve dragon worship; Church distinct, mainstream doctrine not literal magical mechanics. R01-B-002 approved.
- R03-D-003: Veiled Accord's core mandate, records and interaction with Sylvan covered by R02-A-002; historical Accord predates catastrophe per current magic-system.md.
- R03-D-004: People were told demon was banished; actual imprisonment still retained in both versions of world.md §§11–12,18. Preserve reader/character belief separate from author truth.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| world.md | §§11–13,18 | historical/current | R03 | partial | R03-A-001, A-003, C-001–002, D-001–004 |
| politics.md | §§4,7; Clear up #10 | historical/current | R02/R03 | partial | R03-A-002 |
| factions.md | opening, Church, Keepers | current | R03 | partial | R03-A-001–002, C-001, D-001–002 |
| magic-system.md | §§9,20, historical decline | historical/current | R03/R04 | partial | R03-C-001–002, D-001, D-003 |
| bios/aldemar.md | §3, chronology lock | historical/current | R03/R07 | partial | R03-C-001 |
| sanctum-of-embers.md | opening/architecture/archives (reviewed earlier) | current | R03/R06 | partial | R03-C-002 |

R02 coverage remains open pending full audit. Canonical migration still separate.

## R04 — Magic: Batch 1 — author approved (27 December 2026; implementation pending)

### R04-C-001 — Matter and Force
- Old: historical magic-system.md §5 establishes Time, Power, Vitality, Nature, Distance; Force unresolved, additional dimensions possible; effects do not prove dimensions.
- New: current stonehollow.md Industrial weavers establishes Hadrik's mineral sensing, Maren's stress sensing/support, Dorran's Power assistance; Matter and Force explicitly candidate only.
- Recommendation: retain their approved bounded industrial effects; do not lock Matter or Force as dimensions yet. Exact affinities/mechanisms for Hadrik and Maren remain open; Dorran explicitly Power. Preserve mundane engineering and exhaustion limits.
- Owner: magic-system.md taxonomy, stonehollow.md individual applications. Downstream: mine setting and Kaelin learning.
- Decision: Approved: retain bounded industrial abilities, Matter and Force remain unconfirmed dimensions; exact affinities/mechanisms for Hadrik and Maren open; Dorran Power.

### R04-C-002 — Persistent magical infrastructure
- Old: historical magic-system.md §15 recognizes persistent bindings/artifacts, but creation, energy, maintenance and longevity mechanics deferred.
- New: current sanctum-of-embers.md Architecture/Everyday magical infrastructure establishes ancient still-functioning elevators/ascension platforms, aqueducts, lighting, thermal systems, reinforced architecture and fountains; some work, others fail, and Keepers can operate some without reproducing them.
- Recommendation: preserve newer concrete examples and general principle that operating a persistent weave does not imply knowing how to create/repair it. Keep construction, energy source and maintenance open. No general availability of ancient infrastructure across Valdren.
- Owner: magic-system.md persistent weave principle; sanctum-of-embers.md local devices. Downstream: distinction ancient vs current craft.
- Decision: Approved: keep all newer ancient infrastructure examples; some surviving systems can be operated without understanding how to create or repair them. General construction, energy and maintenance mechanics open.

### R04-C-003 — Magical archive mental interface
- Old: historical magic-system.md §5 cautions that an effect doesn't prove a dimension; Perception unestablished. §4 distinguishes seeing a weave from understanding it.
- New: sanctum-of-embers.md Archivist's Stations establishes mental catalog impressions and possible illuminated paths; not universal knowledge, consciousness, or a general telepathy dimension.
- Recommendation: preserve the device as a specialized persistent weave without adding a general telepathic/knowledge-manipulation capability or confirming dimensional composition. It retrieves cataloged information only.
- Owner: sanctum-of-embers.md for artifact; magic-system.md for principle/unknown dimension. Downstream: library discovery scene.
- Decision: Approved: preserve specialized Archivist's Stations as local catalog retrieval artifacts; no general telepathy dimension/capability or established consciousness implied.

### R04-C-004 — The Chamber of First Threads
- Old: historical magic-system.md §§4,7,20: perception distinct from understanding, cultivation through practice; origin of affinity and acquisition open.
- New: sanctum-of-embers.md Chamber of First Threads explicitly presents accessible structured threads for discovery/training; novice compatibility required, no guaranteed new affinities/mastery.
- Recommendation: preserve new chamber as magical training aid; it makes discovery and experimentation easier but does not automatically grant dimensions or mastery. Keep mechanics of Kaelin's Power awakening separate from generic teaching rules.
- Owner: sanctum-of-embers.md for chamber, magic-system.md for progression; Kaelin's bio for character-specific awakening. Downstream: temple sequence.
- Decision: Approved with author clarification: Chamber of First Threads is an extraordinary teaching aid originally designed for children; facilitates compatible novices' discovery and practice, not automatic dimensional access or mastery. No new mechanics implied.

### R04-A-001 — Innate magic versus conscious weaving
- Old: historical magic-system.md §14 distinguishes innate displacement/sensing/carpace from conscious weaving.
- New: current elderwood.md Ecology and magic gives abundant minor magical traits in plants and wildlife (luminous insects, warmth-retaining flowers, sensitive rabbits); intelligent peoples follow common threading rules.
- Recommendation: preserve and explicitly generalize older distinction to plants/animals across regions. Innate effects can resemble purposeful weaves, but do not prove the organism accesses a named dimension or consciously weaves.
- Owner: magic-system.md general boundary, ecology/species profiles particular traits. Downstream: wonder and classification.
- Decision: Approved: explicit distinction between innate magical characteristics in plants/creatures and conscious threadweaving; innate effects do not prove named dimensional affinities.

### Previously settled magical topics (no repeat approval)
- R04-D-001: Everyday specialist magic and nonmagical majority approved R02-B-004.
- R04-D-002: Hall of Threads and destroyed Sanctum multi-weaving curriculum approved R02-B-005, R03-C-002.
- R04-D-003: Same fundamental magic for clergy approved R03-A-002; current elves-and-dwarves.md and elderwood.md extend common rules to other intelligent peoples.
- R04-D-004: Current magic-system.md §§1,9,21 scopes two author-established living multi-weavers to present-day Eldara; older global wording superseded, other continents unknown.
- R04-D-005: Nhaleth multi-dimensional knots explicitly locked in current magic-system.md §17 and bios/monsters/nhaleth.md §6, host dependent; no new dimension, no independent multi-weaving.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| magic-system.md | §§4–5,7,9,14–15,17,20–21 | historical/current | R04 | partial | R04-C-001–004, A-001, D-001–005 |
| stonehollow.md | Industrial weavers | current | R04/R02 | partial | R04-C-001 |
| sanctum-of-embers.md | Architecture, everyday infrastructure, Archivist stations, Chamber | current | R04/R06 | partial | R04-C-002–004 |
| elderwood.md | Ecology and magic | current | R04/R05 | partial | R04-A-001 |
| elves-and-dwarves.md | Relationships and magic | current | R04/R05 | partial | R04-D-003 |
| bios/monsters/nhaleth.md | §6 | current | R04/R07 | partial | R04-D-005 |

R03 coverage remains open for full audit. No canonical file changes.

## R05 — Ecology and creatures: Batch 1 — author approved (27 December 2026; implementation pending)

### R05-A-001 — Owlbear
- Old: historical world.md §15 and geography.md §§6,18 list owlbear among Elderwood creatures; woodland-creatures.md clearance #5 explicitly notes it is not in proposed catalog.
- New: current elderwood.md Ecology and magic/Wondrous creatures establishes extensive ecological catalog including unicorns, fairies, sprites, nymphs and other native wildlife, but no owlbear.
- Current: geography.md §§6,18 retains old list.
- Recommendation: choose whether to retain owlbear as an existing rare creature or retire it in favor of newly developed fauna. Prefer retire from active canon if the newer ecosystem is intended to be the creature foundation; no mandatory encounter. Do not confuse omission with automatic supersession.
- Owner: elderwood.md/ecology and geography index. Downstream: earlier encounter proposal, not changed.
- Decision: Approved: retire the owlbear from active fictional canon; older references become superseded. Downstream prose/scene implications recorded only.

### R05-C-001 — Treants and Grovekeepers
- Old: historical geography.md §§6,18 lists treant; woodland-creatures.md proposes Grovekeeper, ancient tree-like being, and explicitly asks whether same creature, relative or distinct.
- New: elderwood.md establishes rich forest ecosystem and living ancient trees but neither specific creature is profiled.
- Current: geography.md retains treant; woodland-creatures.md remains proposed.
- Recommendation: retain a single rare tree-like being if desired, use distinctive Grovekeeper name rather than creating two nearly redundant species. Origin and conscious weaving remain open. If author prefers not to include either, retire both from active world canon.
- Owner: elderwood.md/ecology. Downstream: no required appearance.
- Decision: Approved: retain the Grovekeeper as the distinctive rare tree-like being rather than maintaining a redundant treant species; no new origins or powers established.

### R05-C-002 — Moss Sprites and older proposed catalog
- Old: woodland-creatures.md proposed Moss Sprites as tiny moss/leaf/root beings; also Wispflies, Barklings, Silverhart, Bramblehorn and others, all explicitly proposals. Fairies already proposed separately.
- New: elderwood.md Wondrous creatures locks sprites as small bark/root/leaf-associated beings distinct from winged fairies; fairies, luminous insects and similar minor wildlife present.
- Recommendation: new sprite description wins; Moss Sprite may be a local name/variety only if approved later, not automatically a separate species. Keep other unapproved catalog entries as idea backlog, not canon; no wholesale promotion.
- Owner: elderwood.md; older proposed catalog archived/referenced as ideas. Downstream: avoid duplicate creatures.
- Decision: Approved: adopt newer ecosystem; preserve compatible unapproved older catalog ideas as possible future development, not automatically canon or mandatory appearances.

### R05-B-001 — Varkesh named dens and territories
- Old: historical varkesh.md §§2,10 and politics.md §8 leave territories unnamed; bands roam, no Book One homeland visit.
- New: elderwood.md Varkesh territories establishes named Blackroot Den, Broken Fang, Drowned Hollow, Redstone Warrens and Hollow Teeth, with approximate dynamic population ranges including noncombatants. New varkesh.md §4 develops den/clan hierarchy.
- Current: varkesh.md §§2,10 still says exact territories and named dens open, despite specific Elderwood locations.
- Recommendation: newer named dens and population estimates stand as snapshots, not exhaustive fixed borders; cross-reference them in species bio. No change to Book One scope.
- Owner: elderwood.md for place-specific territories, varkesh.md for species behavior.
- Decision: Approved: named Varkesh dens, dynamic territories and approximate population estimates from newer canon stand; cross-reference species bio.

### R05-B-002 — Giants as monsters and societies
- Old: historical giants.md §§1,6,9 treats giants as monsters, not a nation, with body held too big by crude weave; culture undecided.
- New: current giants.md Identity and ecology resolves related Grub/Briar/Crag kinds, innate bodily reinforcement not conscious weaving; crag-giant.md describes independent fortified clans, craftsmanship and industry, not a unified nation.
- Current: older summary language in politics.md and world/geography foundations remains less specific.
- Recommendation: newer biology and Crag Giant society stand. Giants are dangerous native beings, often monsters from human perspective, not one unified nation; Crag clans can be genuine societies. No Mire/Pale/Elder species established.
- Owner: giants.md family, individual giant profiles, geography references. Downstream: encounters and species depiction.
- Decision: Approved with author clarification: newer giant innate biology, kinds and Crag Giant societies stand. Independent clans/individuals are the norm; unified giant nations are extraordinarily rare rather than categorically impossible. No actual specific unified giant nation is established by this decision.

### Already-settled ecological points
- R05-D-001: Alpine Lions live/hunt around Sanctum, independent allies not prison guards (R01-C-002).
- R05-D-002: Innate ecological magic distinct from conscious weaving (R04-A-001).
- R05-D-003: Varkesh remain independent native species; Nhaleth's disturbance drives movement without enhancing them (current varkesh.md §3 preserves historical statement).
- R05-D-004: Unicorns and fairies are explicitly established in new Elderwood profile; no reason to ask to approve again. River Nymph older proposal now has newer nymph profile.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| woodland-creatures.md | Clear up, catalog, constraints | historical/current | R05 | reviewed for catalog status; individual proposal disposition pending | R05-A-001, C-001–002 |
| elderwood.md | Ecology, Wondrous creatures, Varkesh territories | current | R05 | partial | R05-A-001, C-001–002, B-001 |
| bios/monsters/varkesh.md | §§2–4,10 | historical/current | R05 | partial | R05-B-001, D-003 |
| bios/monsters/giants.md | Identity, capabilities, constraints | historical/current | R05 | partial | R05-B-002 |
| bios/monsters/crag-giant.md | Society and industry | current | R05 | partial | R05-B-002 |
| bios/monsters/briar-giant.md | Behavior and society | current | R05 | partial | R05-B-002 |

R04 remains open for final coverage including cross-domain review. No canon changes.

## R05 — Ecology and creatures: Batch 2 — author approved (27 December 2026; implementation pending)

### R05-C-003 — Dreadstalker versus Giant Panther
- Old: historical bios/monsters/dreadstalker.md Clear up #2,6, §§5–6 proposes a solitary apex predator with innate apparent displacement; whether it is Kimmi's panther explicitly open.
- New: current bios/monsters/giant-panther.md establishes natural giant feline, patient ambush predator, tough but vulnerable to conventional weapons; no conscious weaving or new powers, abnormal conduct in Book One.
- Current: dreadstalker.md and world.md §15 still hold older unresolved identity link.
- Recommendation: keep giant panther as ordinary (albeit enormous) natural species without displacement. Treat Dreadstalker as a separate possible future creature/idea, not a confirmed identity or ability of this panther.
- Owner: giant-panther.md for Book One predator; Dreadstalker retained as distinct proposal pending approval. Downstream: panther encounter; no scene edits.
- Decision: Approved: retain giant panther as established Book One natural predator without displacement; Dreadstalker is a separate future creature idea, not the panther.

### R05-C-004 — Why the panther is behaving abnormally
- Old: historical world.md §15 and geography.md §6 lock migration as Nhaleth's prison fails; panther one of creatures that fled.
- New: giant-panther.md Elderwood specimen says organized patrol attack is atypical, ecological explanation unresolved; no corruption/possession established. Elderwood.md Moral ecology distinguishes native wildlife from alien Nhaleth.
- Recommendation: preserve Nhaleth-driven ecological displacement as established context; don't make panther a demon servant or grant new abilities. Exact cause of attacking an organized patrol remains open (rather than inventing hunger, desperation or direct compulsion).
- Owner: giant-panther.md for specimen, world.md for wider disturbance. Downstream: tactical/emotional scene context.
- Decision: Approved: retain Nhaleth-driven ecological displacement and normal predator behavior; abnormal patrol attack remains partly unexplained, no possession or corruption established.

### R05-B-003 — Elves and dwarves as independent civilizations
- Old: historical world.md §6 treats elves as optional, dwarves primarily as craft, homelands/lifespans/relations open; excludes elven origin of weaving.
- New: elves-and-dwarves.md Elves/Dwarves/Relationships establishes independent distant kingdoms and mountain communities; approximate lifespans 400–600 and 180–250 years respectively, trading and diplomacy, diverse occupations, same fundamental threadweaving.
- Current: world.md §6 retains outdated "homelands, lifespans and relations open" blanket wording and reductive dwarven statement.
- Recommendation: newer detailed peoples stand. Preserve no special elven origin of threadweaving and no requirement for major Book One participation; actual homeland names/details remain open.
- Owner: elves-and-dwarves.md; world.md overview. Downstream: supporting cast and world scope.
- Decision: Approved: newer elves/dwarves civilizations and approximate lifespans, trade, diplomacy and independent political status stand. No special origin of threadweaving or mandatory major Book One involvement.

### R05-C-005 — Rare Varkesh coalitions and historical wars
- Old: historical varkesh.md §1 says Varkesh do not conquer land or destroy civilization; politics.md §8 contains proposed Kharzug rumor/stronghold.
- New: current varkesh.md §3 accepts in principle rare exceptional leader uniting thousands and threatening kingdom, occupied lost fortress, failed eradication campaign; exact details not developed.
- Recommendation: Varkesh are persistent dispersed raiders normally, but rare large coalitions can seriously threaten a kingdom. Do not promote rumored Kharzug or a specific historical war/name/outcome to established fact yet.
- Owner: varkesh.md species/history. Downstream: military history and rare threats.
- Decision: Approved: newer Varkesh canon is foundation; retain compatibility with normal dispersed raiders and rare exceptional large coalitions threatening kingdoms. No specific Kharzug/war details inferred.

### R05-B-004 — Scope of Nhaleth's historical catastrophe
- Old: historical world.md §12 says terrorized "the world" for decades, not geographically specific.
- New: current elves-and-dwarves.md Historical and narrative boundaries establishes regional rather than global catastrophe, no elven/dwarven civilizational participation in defeat/imprisonment; some living elves could remember that era.
- Current: world.md §12 retains worldwide-sounding language.
- Recommendation: preserve decades of terror and newer developed catastrophe, but clarify regional impact (not literal worldwide war). Preserve nonparticipation of distant civilizations, and allow individual historical knowledge to remain open.
- Owner: world.md historical overview and elves-and-dwarves.md historical boundary; bio chronology references. Downstream: avoid accidental global backstory.
- Decision: Approved: newer regional geographic scope of catastrophe, not worldwide; retain prolonged devastating history and physical evidence/scars as already approved. Distant elven/dwarven civilizations did not participate.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| world.md | §§6,12,15 | historical/current | R03/R05 | partial | R05-C-003–004, B-003–004 |
| bios/monsters/dreadstalker.md | Clear up, §§5–6 | historical/current | R05 | partial | R05-C-003 |
| bios/monsters/giant-panther.md | identity, behavior, specimen | current | R05 | partial | R05-C-003–004 |
| elves-and-dwarves.md | Elves, Dwarves, Relationships, historical boundaries | current | R05 | partial | R05-B-003–004 |
| bios/monsters/varkesh.md | §§1,3–4 | historical/current | R05 | partial | R05-C-005 |
| politics.md | §8 | historical/current | R02/R05 | partial | R05-C-005 |

Other next topics: review creature profiles and ancient-location/primordial/character connections; no canon changes.

## R06/R07 — Ancient locations and primordial beings: Batch 1 — author approved (27 December 2026; implementation pending)

### R06-C-001 — The original prison's physical location
- Old: historical geography.md §§13–14 and bios/oruun.md §2 establish original cage at mountain-top ledge on Hollow Mountain, Underhollow lower and distinct.
- New: current raw/narrative-ideas/act-one-cage-fraying-foreshadowing.md proposes vast cavern beneath mountain with pillars anchoring immense multicolored morphing web; explicitly marked proposed literary direction and requires location/mechanism reconciliation.
- Current: geography.md and bios/oruun.md retain mountain-top ledge.
- Recommendation: adopt cavern as physical setting of original cage if author explicitly chooses it, because it matches the later visual concept; retain Underhollow as distinct lower emergence point, exact elevation/route within mountain open. Do not treat proposed cutaway or full escape timing as canon automatically.
- Owner: geography.md and bios/oruun.md; magic-system.md for binding. Downstream: map, opening foreshadowing, finale; no scene edit.
- Decision: Approved: newer prison design wins — original cage is within a vast cavern beneath/inside the mountain, stone pillars anchor a moving multicolored weave, not the old exposed mountain-top ledge. Final prison name unresolved; Hollow Mountain remains a working reference until naming resolved. Underhollow remains distinct lower emergence location unless later canon explicitly changes it. Exact routes, binding mechanics and escape chronology remain open.

### R06-C-002 — The Sanctum's ancient trials
- Old: historical geography.md §12 references 20 December draft's ancient constructs, chambers and trials, guardian lizards. Draft trial details not locked.
- New: current sanctum-of-embers.md Architecture explicitly prioritizes wonder, civilization and loss over puzzle-solving. New Chamber is elementary training now approved for children (R04-C-004); current bios/dragon-guardians.md establishes curious companions, no prophecy/boons.
- Current: geography.md §12 still carries old trial reference.
- Recommendation: keep extraordinary structures, instructional experiences and ancient learning; discard generic temple puzzles or guardian-imposed trials as mandatory canon. Children's exercise can be called a test without actual magical gatekeeping or reward.
- Owner: sanctum-of-embers.md; guardian bio for behavior. Downstream: temple scene design.
- Decision: Approved: newer Sanctum design; retain educational experiences, ancient wonders and training chamber, retire generic mandatory puzzles/trials and guardian-imposed gatekeeping.

### R06-B-001 — Verdant Hollow's protective nature
- Old: historical bios/yigoryl.md §§2,7 and geography.md §8 call canyon protected from evil, not entirely.
- New: verdant-hollow.md Protection describes resistance to hostile supernatural corruption, difficult access but not perfect immunity. Current elderwood.md Moral ecology makes native predation, cruelty, Varkesh and giants part of life; Nhaleth is incompatible alien corruption.
- Current: bios/yigoryl.md still says protected from evil.
- Recommendation: new nuanced protection wins; sanctuary resists hostile supernatural corruption in particular, not moral evil or ordinary predators/death. It is a refuge, not invulnerable fortress.
- Owner: verdant-hollow.md for protection, bios/yigoryl.md for entity/moral alignment. Downstream: sanctuary stakes.
- Decision: Approved: newer sanctuary protection resists hostile supernatural corruption; not impervious or impregnable, does not exclude ordinary native life/death or moral wrongdoing by definition.

### R07-B-001 — Yigoryl's physical identity
- Old: historical/current bios/yigoryl.md §1 describes immense tree, age unknown, repeatedly uses "it"; author truth planet's life energy to a degree; Nature affinity.
- New: current verdant-hollow.md Yigoryl explicitly female primordial tree, approximate height 1,500–2,000 feet, trunk 250–350 feet in diameter, canopy nearly a mile, roots for miles; does not collectively shed leaves or enter winter dormancy. Older primordial nature/limits remain.
- Recommendation: adopt newer female identity and scale, retain older Nature and life-energy truth, unknown origins and agency limits; no need to disclose all physical metrics or planetary nature to reader.
- Owner: bios/yigoryl.md entity identity; verdant-hollow.md references location/ecosystem. Downstream: description/continuity.
- Decision: Approved: adopt newer female primordial identity, monumental physical description and ecology; compatible earlier Nature/life-energy truth and mystery remain.

### R07-A-001 — Yigoryl and Sylvan's communication
- Old: historical/current bios/yigoryl.md §§5–7 establishes caretaker/reverence, communication rare and not ready answers; fuller relationship unspecified.
- New: verdant-hollow.md Personality and communication says centuries-developed relationship; rarely if ever recognizable telepathic speech, impressions/emotions, subtle physical motions and surrounding life, sometimes corrective or teasing. Current elderwood.md establishes Sylvan's perspective.
- Recommendation: preserve both reverence and familiar relationship; favor nonverbal impressions rather than ordinary dialogue, no general new telepathy capability or convenient exposition. Staff's connection with Kimmi remains separate and its communication can develop.
- Owner: bios/yigoryl.md and bios/sylvan.md relationship, verdant-hollow.md setting reference. Downstream: character interaction.
- Decision: Approved: preserve centuries-old affectionate/familiar caretaker relationship and reverence, primarily nonverbal impressions/emotions and subtle manifestations, rare if any recognizable spoken telepathy; no convenient exposition or generalized telepathy.

### Coverage additions and known earlier approvals
- R06-D-001: New Verdant Hollow contains tree, home and grotto (R01-C-001); research collection (R01-A-001); old travel estimate superseded (R01-C-006).
- R06-D-002: Sanctum's surviving Keepers, former unique multi-weaving school and infrastructure already approved (R01-B-002, R03-C-002, R04-C-002–004).
- R06-D-003: The Underhollow label and distinct first emergence point approved R01-B-003.
- R07-D-001: Yigoryl supports life rather than moral good; approved Elderwood ecology and R05 decisions reinforce; specific sanctuary boundary is R06-B-001.
- R07-D-002: Pending narrative ideas first-demon-fight-retreat-and-yigoryl.md and yigoryl-distress-staff-release.md do not change locked chronology, gift or defeat automatically. Record downstream for separate spine review.

| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| geography.md | §§8,12–14 | historical/current | R06 | partial | R06-C-001–002, B-001 |
| bios/oruun.md | §2 | historical/current | R06/R07 | partial | R06-C-001 |
| raw/narrative-ideas/act-one-cage-fraying-foreshadowing.md | Visual direction/status | current | R06 | read as proposal | R06-C-001 |
| sanctum-of-embers.md | architecture/Chamber | current | R06 | partial | R06-C-002 |
| bios/dragon-guardians.md | identity/limitations | current | R06/R07 | partial | R06-C-002 |
| bios/yigoryl.md | §§1–2,5–7 | historical/current | R06/R07 | partial | R06-B-001, R07-B-001, A-001 |
| verdant-hollow.md | Yigoryl, Protection, Personality and communication | current | R06/R07 | partial | R06-B-001, R07-B-001, A-001 |
| raw/narrative-ideas/first-demon-fight-retreat-and-yigoryl.md; yigoryl-distress-staff-release.md; sanctum-ancient-weave-discovery.md | status and setting boundaries | current | R06/R07 | read as proposal/literary direction | R06-C-002, R07-D-002 |

No canonical file or narrative artifact changes.

## R07 — Primordial entities and antagonists: Batch 2 — author approved (27 December 2026; implementation pending)

### R07-C-001 — Oruun's memory of the primordial dragon
- Old: historical bios/oruun.md §§1,3,8: mountain as old as planet, remembers primordial entity before time. Historical raw/decisions.md confirms dragon looking upon barren earth rock and making a sun; Oruun remembers the entity but references it discreetly.
- New: current magic-system.md §18 clarifies dragon's full manifestation is dimensionally incompatible, possible future vision inspires curiosity rather than prophecy.
- Current: bios/oruun.md still says saw the primordial entity before time and is as old as planet.
- Recommendation: preserve Oruun as ancient mountain who remembers dragon's primordial encounter with Avernesh; do not state that Oruun predates the planet or define literal physical chronology before time. He may remember the dragon without knowing all of its nature. Preserve mystery and discreet disclosure.
- Owner: bios/oruun.md; world.md cosmology/magic-system.md for dragon. Downstream: primordial reference; no scene edits.
- Decision: Approved: Oruun is as old as Avernesh itself; the Dragon existed before Oruun and was already present when Oruun came into existence (figuratively, when he was born). Oruun remembers the Dragon's primordial encounter. Do not establish precise cosmological chronology or literal conditions before time.

### R07-B-002 — Dragon lizards' role
- Old: historical geography.md §12 mentions guardians/trials; historical magic-system.md §18 projects three tiny talking lizards, and raw/decisions.md open list refers to potential rare boon.
- New: current bios/dragon-guardians.md establishes Aurex, Vael, Solis as curious independent noncombatant companions drawn to Kaelin's multi-weaver potential, with no bestowed Power, prophecy or boons; exceptional brief eye flash only a momentary distraction.
- Recommendation: adopt newer companions and remove stale boon/test-gatekeeper assumptions. Keep source dragon, tiny form, elevated speech/chorus, shared-mind mechanics open. No additional combat capability.
- Owner: bios/dragon-guardians.md; magic-system.md projection rules. Downstream: guardian encounter and companionship.
- Decision: Approved: newer dragon-guardian canon wins: curious, independent noncombatant companions, no bestowed Power, prophecy, boons or gatekeeping; retain dragon connection, elevated diction and chorus, and the exceptional momentary eye-flash distraction. Shared-mind mechanics remain open.

### R07-A-002 — Aldemar's extraordinary breadth
- Old: historical bios/aldemar.md Clear up #13/§6 leaves exact dimensions open, proposal lists Time, Power, Vitality, Distance.
- New: current raw/decisions.md 23 December Aldemar's mastery and final act (author-approved journey design) directs mastery across four or five dimensions, persistent weaves, one or more familiars, magical items developed in his study; exact dimensions and mechanics open.
- Current: bios/aldemar.md still lacks that broader approved characterization.
- Recommendation: preserve his four-or-five-dimensional breadth, persistent weaves, familiars and developed artifacts as established capability/design direction, without fixing exact dimension names, points in chronology or individual mechanics. Do not infer familiar creation is universal magic.
- Owner: bios/aldemar.md with reference to approved journey design; magic-system.md for mechanics. Downstream: historical story presentation, no spine edit.
- Decision: Approved: preserve Aldemar's mastery across four or five dimensions, persistent weaves, familiars and magical artifacts developed in his study; leave exact dimensions and mechanics open.

### R07-A-003 — Aldemar's guilt
- Old: historical bios/aldemar.md describes centuries of torment and beloved former champion, but fuller emotional motivation open.
- New: current raw/decisions.md 23 December Aldemar's mastery and final act documents haunted by lives taken through him, does not forgive himself, reassures Sylvan she was not to blame; his choice to do good is not objective responsibility for Nhaleth's acts.
- Current: bios/aldemar.md retains general tortured state but the specific approved emotional truth is absent.
- Recommendation: keep the former beloved champion and newer guilt/shame despite lack of moral culpability; keep compassion toward Sylvan. Treat exact final-act execution and book placement separately from this character truth.
- Owner: bios/aldemar.md. Downstream: future emotional journey, not changed.
- Decision: Approved: keep both beloved former champion and centuries of torment, together with guilt, shame and desire to redeem damage inflicted through him, despite no moral culpability for Nhaleth's deeds. Preserve compassion toward Sylvan.

### R07-C-002 — Nhaleth and the Demon Lord's motivations
- Old: historical/current bios/monsters/nhaleth.md §§4–5 locks need for replacement host (Kaelin), escape, survival; Demon Lord hates Dragon, separate beings.
- Raw draft current raw/raw-monsters.md Nhaleth origin and motivation proposes Demon Lord maliciously harming a world associated with the dragon, rather than conquering for territory, and Nhaleth introduced through the opening. Lock in raw/decisions.md confirms hatred, off-page lord, accidental rift, host need; does not explicitly lock every draft motive.
- New: current magic-system.md §18 clarifies dragon's curiosity and interest in Avernesh; current Nhaleth bio locks multidimensional knots. No established explicit direct command/control relationship from lord to Nhaleth.
- Recommendation: preserve host survival/escape and the larger alien rivalry as background; author may confirm malicious harm to the dragon-associated world as the Demon Lord's motive. Do not infer Nhaleth is a puppet or that the lord will appear. Keep Nhaleth's precise independent motives open beyond established survival/escape and host need.
- Owner: bios/monsters/nhaleth.md and world.md cosmology.
- Decision: Approved: keep both Nhaleth's survival, escape and replacement-host motivations and the Demon Lord's malicious desire to harm the Dragon-associated world rather than conquer it. Nhaleth is not a puppet; preserve his independent agency without defining unestablished mechanics or additional motives.

### Already settled (no repeat approval)
- R07-D-003: Dragon's curiosity about possible future and dimensional incompatibility already carried in current magic-system.md §18/world.md §14.
- R07-D-004: Host-dependent multidimensional knots explicitly locked; R04-D-005.
- R07-D-005: Regional catastrophe, prolonged history, former champion and no global elven/dwarven participation covered earlier.
- R07-D-006: Adopted cavern physical design, name open (R06-C-001); check all old ledge references in migration. Full escape and ending remain in proposed narrative restructuring, not automatic change from physical design approval.

### Coverage additions
| Source | Sections | Snapshot | Pass | Status | Findings |
|---|---|---|---|---|---|
| bios/oruun.md | identity, history, knowledge | historical/current | R07 | partial | R07-C-001 |
| magic-system.md | §18 | historical/current | R07/R04 | partial | R07-C-001–002, B-002 |
| bios/dragon-guardians.md | identity/limitations | current | R07 | reviewed for role | R07-B-002 |
| bios/aldemar.md | capabilities, emotional history | historical/current | R07/R08 | partial | R07-A-002–003 |
| raw/decisions.md | Dec 21, Dec 23 mastery/final act, Dec 27 locks | current | R07 | partial | R07-C-001–002, B-002, A-002–003 |
| raw/raw-monsters.md | Nhaleth origin/motivation draft and author answers | current | R07 | partial | R07-C-002 |
| bios/monsters/nhaleth.md | §§4–6 | historical/current | R07 | partial | R07-C-002, D-004 |

No canon edits.

## R09 — Cross-domain consistency: Batch 1 — author approved (28 December 2026; implementation pending)

These are approved downstream impact dispositions, not authorization to regenerate narrative artifacts or to change the existing plot. Review against pinned current snapshot `333334f8a0f9ac0dd0895e9960409a55d448b2cf`.

### R09-B-001 — Verdant Hollow destination
- Existing spine: points 9, 13, 14 and gaps refer to Verdant Hollow and Yigoryl's Canyon as separate destinations or use the canyon for recovery, staff gift and choosing.
- Approved canon: R01-C-001, R01-C-006 establish Verdant Hollow as the encompassing sanctuary with Yigoryl, Sylvan's home and grotto; old travel time superseded.
- Decision: Approved: update downstream narrative artifacts to use Verdant Hollow as the destination; preserve emotional events and reassess travel distances separately. Do not establish the older canyon name as an independent destination.
- Impact: spine, acts, journeys, scene/beat references, worldstate and prose where relevant; mapping remains open.

### R09-B-002 — Alpine Lions
- Existing spine: hinge states Alpine Lions live and guard the cage.
- Approved canon: R01-C-002 establishes independent creatures of the mountain country surrounding the Sanctum, not prison guards.
- Decision: Approved: remove prison guardianship from spine and associated narrative plans; allow natural encounters in the mountain journey without requiring one.
- Impact: spine hinge, any derivative scene/beat or journey references, geography.

### R09-C-001 — Stonehollow scale
- Existing narrative: spine points 3 and 7 mention mining outpost and mine fight; older depiction may be inconsistent with expanded settlement.
- Approved canon: R01-C-004 establishes a fortified prosperous settlement of approximately 1,800–2,500 inhabitants, with military presence.
- Decision: Approved: review Act One scenes for inconsistencies with the expanded settlement; preserve mine encounter, character interactions and emotional beats; revise only what is necessary.
- Impact: scene cards, beats, setting context and existing prose targeted for later audit, not automatic rewrites.

### R09-C-002 — Sanctum narrative experience
- Existing spine: point 11 centers on Power discovery and awakening the three lizards.
- Approved canon: R01-B-002, R03-C-002, R04-C-002–004, R06-C-002 and R07-B-002 establish ancient center of civilization, lost multi-weaving instruction, surviving worship, infrastructure and educational discoveries.
- Decision: Approved: preserve Kaelin's awakening but substantially enrich the Sanctum experience in future scene planning; it should be more than a brief visit. No additional mandatory scenes, beats, instruction in multi-weaving, or powers established.
- Impact: spine/act expansion review, character and reader journeys, scene and beat planning.

### R09-B-003 — Original prison design and separate ending decision
- Existing spine: points 12 and 16, related hinges/gaps and historical geography retain the original prison concept and return for final battle.
- Approved canon: R06-C-001 locates the original cage in an immense mountain cavern with pillars anchoring moving multicolored containment; exact location name, mechanics and escape chronology remain open.
- Decision: Approved: propagate the new physical design throughout NDL including planned Act One foreshadowing cutaway; keep proposed Book One ending restructuring as a separate story decision rather than changing it automatically during canon reconciliation.
- Impact: geography, spine, cage foreshadowing proposal, acts, journeys, scenes, beats and relevant prose; preserve distinction from Underhollow and withhold host identity as established.

### Coverage and checkpoint
- Reviewed: `domain/anvernish/book1/spine/spine.yaml` (points, hinges, gaps), `domain/anvernish/book1/spine/narrative-design-brief.md` (central narrative purpose and antagonist), `domain/anvernish/raw/narrative-ideas/act-one-cage-fraying-foreshadowing.md`, `first-demon-fight-retreat-and-yigoryl.md`, and `yigoryl-distress-staff-release.md` (proposals only).
- Approved decisions: 55 cumulative (50 prior, 5 R09 batch 1).
- Remaining: R09 additional downstream review and final source-section coverage verification. R01 geographic naming, maps and routes remain partially deferred; no claim of exhaustive source coverage. R08 surfaced no additional decisions in the previous review, but coverage verification remains pending.
- No canonical files, journeys, scene cards, beats or prose edited; no merge authorized.

## R09 — Cross-domain consistency: Batch 2 — author approved (28 December 2026; implementation pending)

### R09-B-004 — Nysera and the Veiled Accord
- Existing: book1/spine/nysera-arc.yaml and act-2.yaml leave headquarters location and ranks unnamed; this is compatible with reader withholding but stale as a statement of author knowledge.
- New: world/veiled-accord.md and R02-A-002 establish Timberfall headquarters, approximately 200 members, named leaders and central multi-weaver monitoring mandate alongside frontier defense.
- Decision: Approved: incorporate the established institutional facts into Nysera's journey and future scene context when relevant, while preserving the reader-facing mystery and her unresolved distrust of Kaelin. Do not require all leaders or headquarters to appear, invent formal authority over Sylvan, or establish Nysera's exact rank.
- Impact: Nysera arc, Act 2/4 plans, relevant scene context and character-versus-reader knowledge.

### R09-B-005 — Initial worldstate stale uncertainties
- Existing: book1/worldstate/initial.yaml lists king's name and possible Dreadstalker/panther identity as open, and describes the Watch as military.
- New: world/valdren-government.md establishes King Edric Valemont; R05-C-003 distinguishes the natural giant panther from Dreadstalker as a separate future creature idea; R02-C-002 establishes Royal Watch roles.
- Decision: Approved: reconcile initial worldstate with approved canon; remove stale uncertainties, distinguish the two creatures without promoting Dreadstalker to active Book One canon, and retain protective, law-enforcement and patrol functions of the Watch. Do not introduce later developments into earlier temporal scopes. Persistent static truth remains in authoritative world files; reference rather than unnecessarily duplicate it.
- Impact: initial state, affected state/context projections, continuity validation and state provenance; preserve historical snapshots.

### R09-B-006 — Discovery of Power versus mastery
- Existing: book1/spine/kimmi-arc.yaml says Kaelin is "handed Power"; kaelin-arc.yaml and spine.yaml describe him following the weave and discovering a second dimension.
- New: R04-C-004 establishes the Chamber of First Threads as a teaching aid, never an automatic grant of access/mastery; R07-B-002 establishes no lizard boon.
- Decision: Approved: align journey wording and milestones to distinguish discovery of a dimension, development of capabilities, and mastery. Kaelin discovers Power through his own capabilities; infrastructure can facilitate discovery; the lizards grant no magic. Exact discovery choreography remains open.
- Impact: Kaelin and Kimmi arcs, Act 2 scene planning, milestone/delta tags, magic context and reader disclosure.

### R09-C-003 — Aldemar rift placement
- Existing: book1/spine/act-1.yaml has optional unplaced act1-rift; act-3.yaml includes act3-rift as an explicit alternative, not a second occurrence. Current spine.yaml hinge directs early Act 1 after Kaelin's deliberate weave-sight and Time demonstration; aldemar-arc.yaml includes mastery and horror.
- Decision: Approved: align act plans with the spine's early Act 1 direction; retain one rift interlude after Kaelin's established demonstrations, showcase Aldemar's extraordinary mastery without revealing eventual possession or survival. Exact placement remains open. Do not remove other distinct historical flashbacks or create a duplicate interlude.
- Impact: Act 1 and Act 3 planning, Aldemar and reader journeys, scene prerequisites and disclosure.

### R09-C-004 — Nhaleth and earlier reader foreshadowing
- Existing: book1/spine/nhaleth-arc.yaml and act-2.yaml set cryptic prison stretching during journey to Sanctum; initial worldstate already distinguishes objective imprisonment, failing cage and displaced creatures from public belief and reader knowledge.
- New: proposed Act One cage-fraying cutaway and R09-B-003 establish earlier foreshadowing direction; R07-C-002 establishes independent Nhaleth agency and distinct Demon Lord motives.
- Decision: Approved: align Nhaleth journey and reader-disclosure progression with earlier Act One foreshadowing direction, withholding identity, Aldemar's survival and precise disturbance mechanism. Distinguish Nhaleth's survival/escape/replacement host from the Demon Lord's motive. Do not reveal full escape early or promote the proposed revised Book One ending; final scene placement/wording and implementation remain subject to narrative planning.
- Impact: Nhaleth arc, Act 1 and Act 2 plans, reader learn/wonder/withhold and context selection; the later escalation and ultimate book ending require separate narrative decision.

### Coverage additions and checkpoint
- Reviewed pinned current tree and book1/spine/{aldemar,kaelin,kimmi,nhaleth,nysera,sylvan}-arc.yaml, act-1 through act-4.yaml, book1/worldstate/initial.yaml, world/veiled-accord.md, world/valdren-government.md, scenes/100-ordinary-life/scene.yaml and prose/prose.md, scenes/190-panther-encounter/scene.yaml. Coverage remains partial, not exhaustive.
- Existing Aldemar mastery and guilt, Kaelin and Kimmi mature capabilities and emotional trajectories, Nhaleth knotting and hidden host, Nysera's distrust and cooperation are substantially compatible; retain rather than rebuild. Prior R09 sanctuary/lion/prison decisions also apply to explicit stale references in Sylvan arc and act plans.
- Approved decisions: 60 cumulative (55 prior, 5 R09 batch 2).
- No canon or downstream narrative files changed; implementation and independent validation pending; no merge authorized.

## R09 — Downstream scene-artifact audit (28 December 2026; findings, implementation pending)

Read-only audit at pinned snapshot `333334f8a0f9ac0dd0895e9960409a55d448b2cf`. Retrieved 82 current scene artifacts across 14 scenes (14 scene cards, 14 beat files, 14 heatmaps, 14 prose files, 13 current context selections, 13 scene worldstate files). Targeted semantic and reference checks, not an exhaustive line-by-line prose proof or runtime validation. Historical run outputs, revisions, approval records and snapshots excluded from alteration. No additional author decisions counted.

### Findings and implementation dispositions
- R09-D-001: **Scene 135 already exists.** `book1/scenes/135-failing-weave/` contains scene.yaml, beats.yaml, heatmap.yaml and prose/prose.md. It is consistent with the approved cavern and anchored lattice, with repeated repairs and spent threads implying deterioration, and preserves the prisoner's identity and repair source. Integrate this existing interlude into current spine/Act 1 and Nhaleth/reader progression; do not create a second early cutaway or regenerate its prose merely to reconcile canon. Ensure any later cutaway adds a genuine threat delta rather than repeating this image. Its exact mechanics must not be inferred from the depiction. There are no current context/selection.yaml or scene worldstate.yaml for this scene in pinned tree; treat generated artifacts as missing, not as proof of character knowledge. Register and validate the scene in applicable continuity/catalog workflows.
- R09-D-002: **Stonehollow prose can largely survive.** Existing approach and investigation (150, 160) show a mining road, linked ringing irons, trade/barge logistics, stone bridge, watchtower, reinforced entrance, upper yard, hoist, rails and storehouse. The prose focuses on the endangered district and Dain/Renn's rescue. The expanded profile deliberately retains them and existing rails. No explicit conflicting population found in those passages. The town's larger scale, local guard and industrial specialists' availability, evacuation and rescue logistics remain the narrative planning gap; propose targeted setting/context and logistics enrichment, not wholesale rewrites or insertion of every new NPC. R09-C-001 covers review; any consequential change to who is present or why the specialists/guards cannot solve the crisis requires separate author decision. Keep the existing outpost references only as descriptions of a Watch/mine facility associated with the settlement, not the whole settlement's identity.
- R09-D-003: **Preserve panther and aftermath.** Scene 190 explicitly treats it as a giant natural predator; preserves brief Time anticipation rather than extra speed, uncontrolled manipulation of Sylvan's active weave rather than independent Vitality, Brenna's permanent death, and the survival/awakening withheld at the cut. These agree with approved canon. Preserve existing emotional and magical climax; no mandatory rewrite. Scene 185 preserves Sylvan's identity and quarry concealment. Scene 150 beats mention owlbear only as a prohibition, not a depicted or canonical creature; remove stale label if needed without changing the beat's purpose.
- R09-D-004: **Context and catalog are the most significant mechanical issue.** Existing current context selections for 13 scenes use broad foundations (world, geography, politics, magic-system, woodland-creatures) and bios, with no direct references to the new specific Highmere, Stonehollow, Elderwood or other expanded profiles. The checked-in index/catalog.yaml lacks entries for the new settlement/regional/institutional/ancient-location profiles and scene 135. Legacy src/ndl/context.py scans world markdown articles lexically, so missing catalog entries alone do not prove the profiles are inaccessible through every retrieval path. During migration register authoritative artifacts, verify stable IDs and section references, add relevant targeted scene dependencies, rebuild generated catalog/context using the supported workflow, and test actual novelist context for retrieval of approved facts and absence of superseded claims/proposal leakage/future knowledge. Do not globally inject every new profile or modify historical context records.
- R09-D-005: **Continuity and derived artifacts:** preserve approved opening-worldstate temporal scopes; R09-B-005 covers stale king/creature/Watch entries. Recompute affected generated selections, observations and state projections via established workflows only after canon synchronization; preserve immutable historical approvals/runs. Existing heatmaps need change only when intended scene experience changes; descriptions, tags and dependency references can be updated independently of prose. Audit approval/provenance status before treating any regenerated artifact as approved.

### Remaining gates
- No new creative decisions approved here. Stonehollow crisis logistics may need a later bounded scene-design choice; no new definitive locations, specialist absence explanations, or plot events established.
- Final inventory/section coverage verification of historical and current foundations, domain profiles and applicable author decision records remains pending; maps/naming and route details still deferred. Do not mark all passes complete solely because 60 decisions are recorded.
- Canon migration, derived artifact regeneration, runtime validation and merge remain pending. No canonical file, scene artifact, code or generated index changed by this audit.


## Stages 1–3 migration checkpoint — 28 December 2026

Author authorized stages 1–3 only: canon inventory, approved canon migration and validation. No merge, generated context/catalog, spine, scenes, beats, prose, or worldstate changes in this checkpoint. Ten R09 author-approved downstream dispositions remain deferred to stage 4.

### Inventory and coverage

Compared pinned world inventories: 29 historical Markdown files, 46 current Markdown files; every historical world file still has a current counterpart. Retrieved both inventories and all their Markdown contents. Reviewed applicable ledger decisions and current decision-log headings. The previously recorded scene audit remains evidence, not a new scene-edit authorization. Raw conversation archives and every historical source section have not been exhaustively audited; retain P02/V01 as partial, not complete. No new creative choice was required for this migration. The old water-erosion mechanism is no longer a fixed claim because the approved prison decision leaves failure mechanics open. Historical preliminary route durations are not current geographic locks when incompatible with new geography.

### Canon implementation trace

| Decision set | Canon changes / authoritative home |
|---|---|
| R01 all 15 | geography, Verdant Hollow, Sylvan, Ashen Peaks, Stonehollow, Alpine Lions, Highmere; established map facts summarized, route/name gaps retained |
| R02 all 10 (including five recovered approvals) | government, politics overview, world, Accord, Highmere, magic-system and factions; Venn/Wren authority and army strength remain open |
| R03 all 5 | world, factions, magic-system, Sanctum, Aldemar and Nhaleth; regional decades/350 years and physical scars, historical school and belief distinctions |
| R04 all 5 | magic-system, Stonehollow, Sanctum, Elderwood; some items already established and verified rather than rewritten |
| R05 all 10 | Elderwood, woodland proposal catalog, world, geography, Giant Panther/Dreadstalker, Varkesh and giants; species and ecology scope resolved |
| R06/R07 all 10 combined | geography, Sanctum, Verdant Hollow, Yigoryl, Sylvan, Oruun, guardians, Aldemar, Nhaleth, magic-system and relevant character locations; no new plot ending |
| R09 all 10 | Deferred to stage 4; not implemented in narrative artifacts |

The original ledger counts 60 detailed decision headings including downstream decisions, plus five earlier recovered R02 approvals listed separately. Therefore 50 detailed pre-R09 headings plus five recovered approvals are addressed here (55 canon dispositions counting those recovered separately); 10 R09 headings remain downstream. The earlier cumulative count of 60 excluded the separately formatted recovered approvals. The decision IDs and original approvals are retained above.

### Validation results

- 50 targeted positive textual checks passed, representing the canon topics; nine targeted stale-assertion patterns absent across all 46 current world Markdown files (old mountaintop ledge, original cage guardianship, obsolete canyon destination, owlbear, old one-thread school negation, old king proposal, fixed water-erosion assertions, absolute giant-nation prohibition, worldwide terror).
- No historical world file dropped, no world article/bio removed, and no new authoritative lore introduced deliberately. Two character YAML frontmatters have only the approved sanctuary place-name substitutions; other frontmatters unchanged. Older draft material remains available in Git and raw archives. Politics is now an overview pointing to specialized authoritative files, preserving Watch roster and power asymmetry rather than maintaining contradictory legacy proposals.
- Changed 29 world files: `bios/aldric-venn.md`, `bios/aldemar.md`, `ashen-peaks.md`, `bios/dragon-guardians.md`, `bios/kaelin.md`, `bios/monsters/crag-giant.md`, `bios/monsters/alpine-lions.md`, `bios/kimmi.md`, `bios/monsters/nhaleth.md`, `bios/monsters/giants.md`, `bios/monsters/dreadstalker.md`, `bios/monsters/varkesh.md`, `bios/monsters/giant-panther.md`, `bios/oruun.md`, `factions.md`, `bios/yigoryl.md`, `bios/sylvan.md`, `elderwood.md`, `sanctum-of-embers.md`, `geography.md`, `politics.md`, `stonehollow.md`, `highmere.md`, `magic-system.md`, `woodland-creatures.md`, `world.md`, `veiled-accord.md`, `verdant-hollow.md`, `valdren-government.md`.
- Targeted separate consistency review performed, not independent-agent semantic sign-off, full line-by-line proof, runtime NDL validation or complete raw archive coverage. Runtime retrieval and temporal scope validation belong with stage 4 because generated/indexed context remains unchanged. Before merge, finish remaining coverage verification and validate actual downstream context retrieval. No merge authorization given.


## Independent semantic QA — 28 December 2026

A separate read-only validation agent compared historical `18e84a80d9425cea8522799014573f612644a7a8`, expanded `333334f8a0f9ac0dd0895e9960409a55d448b2cf`, and consolidated `b6f1a73d42614a9ce26299dda124f0d5b65bb2f5` against the approved decisions in this ledger. It retrieved and compared all 88 unique world-file versions across the 29/46/46 world inventories, consulted both historical and expanded raw decision logs, and reviewed the 55 canon dispositions, including recovered approvals. Ten downstream R09 dispositions remain explicitly deferred. Parent separately verified that no files were deleted and no changes outside world canon and this ledger occurred; article/bio metadata changes were confined to authorized place-name statements in two character files, and new relative Markdown links resolved.

| Finding | Disposition |
|---|---|
| R05-B-003: Timberfall retained obsolete uncertainty regarding wider elven civilization, lifespan and diplomacy. | Corrected via cross-reference to authoritative elves-and-dwarves profile, preserving only specific local details as open. |
| R06-B-001/R07-B-001: Sylvan bio still asked whether Nhaleth corrupts life. | Corrected; extent, mechanism and limits remain open, not the established fact. |
| R05-C-003: Dreadstalker proposal retained misleading association with the Book One encounter and assertive descriptions of unapproved capabilities. | Sections and traits explicitly treated as proposal; removed association and unestablished Sylvan knowledge, retained distinct Giant Panther lock. |
| R05-C-002 / R05-C-004: woodland catalog unnecessarily reopened fairies and disturbance-driven animal displacement. | Corrected questions to respect Elderwood/world authority; specific creature traits and future manifestations remain proposals. Clarified Sylvan-specific knowledge. |
| R03-A-001: preservation clarity for nature-worship, conventional-god beliefs and weaving-as-craft, without confirming theological truth. | Restored these explicitly approved belief forms to world overview and retained the open question of conventional gods' actual existence. |
| Raw historical decision log still invites rebuilders to use superseded locks without pointing to the approved reconciliation ledger. | Stage 4 governance requirement: add dated precedence guidance for retrieval/rebuild, preserving archived statements verbatim. No raw source edits in this QA correction. |

Independent reviewer concluded the consolidated canon substantially honors the approved decisions and identified no additional creative decision requiring author involvement. The above targeted corrections were verified against source decisions and applied in the QA commit; no narrative design, generated context, raw log or main branch changes. The review establishes a semantic canon QA milestone, not exhaustive proof of every raw conversation, and does not validate actual NDL context retrieval. The remaining raw-log precedence and retrieval/temporal checks are stage 4 dependencies. No merge authorized.
