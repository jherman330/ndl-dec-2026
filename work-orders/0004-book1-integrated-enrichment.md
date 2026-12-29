# Book One integrated enrichment execution plan

Baseline main: c65124481a6835a4c0a551780b0f06467d3c1ef4. Actual Git tag creation is unavailable through the connector; baseline branch baseline/book1-pre-enrichment-2026-12-28 preserves the commit. Work branch: book1-integrated-enrichment. No merge before author review.

## Phase 0 — Canon and Book One scope reconciliation (HITL prerequisite)

Status: R00 and R01 complete. Suspect recovery complete. R02 in author review. Autonomous enrichment remains paused until author approval of this phase. Preserve lifetime character truth and post–Book One material without assigning deferred events to Book Two.

| Pass | Scope | Status |
|---|---|---|
| R00 | Repository inventory; verify prior world canon reconciliation and application | Complete (inventory-level) |
| R01 | Character bios: Kaelin, Kimmi, Sylvan, Nysera, Aldemar, Nhaleth, Aurex/Vael/Solis, Yigoryl, Oruun, supporting cast | Complete |
| R02 | Emotional, identity, responsibility and relationship journeys | In progress — first author review |
| R03 | Power journeys and Book One capability ceilings | Pending |
| R04 | Antagonist and historical journeys; defer liberation, destruction and sacrifice | Pending |
| R05 | World, threat and reader knowledge journeys | Pending |
| R06 | Book/work definition, narrative brief, original spine, V2 and act definitions | Pending |
| R07 | Cross-artifact verification: scene cards, beats, prose, world-state snapshots, tags, heatmaps, visualizations, schemas, tooling, instructions and roadmap | Pending |

### Execution checklist
- [x] R00 Inventory actual paths and dependencies; verify prior world decisions against current files; report exceptions only.
- [x] R01 Reconcile bios against latest canon and scope; preserve lifetime facts.
- [ ] R02 Reconcile emotional/relationship/identity/responsibility milestones and destinations.
- [ ] R03 Reconcile power milestones, demonstrations and end-of-book ceilings; staff received, not mastered.
- [ ] R04 Reconcile Nhaleth and Aldemar tracks; actual escape author-only; preserve later material.
- [ ] R05 Reconcile world and reader journeys; distinguish truth, character knowledge, reader knowledge and inference.
- [ ] R06 Reconcile book definition, brief, spine and acts; preserve V2 as candidate until approved.
- [ ] R07 Classify downstream artifacts retain/revise/relocate/defer/regenerate; preserve valid historical snapshots and existing prose; check generic NDL remains book-agnostic.
- [ ] R08 Final cross-artifact validation and author approval to resume autonomous enrichment.

### HITL protocol
For each pass, inspect actual files before presenting findings. Use stable finding IDs, existing → new canon → recommendation, affected paths and status. Present manageable batches with counts (identified, approved, applied, outstanding); do not invent totals before audit. Record author decisions, apply approved changes on the working branch, commit and record evidence. Do not reopen settled canon absent a concrete conflict. No merge or promotion without approval.

### Decision ledger
| Finding | Pass | Existing / new canon / recommendation | Author decision | Status | Evidence |
|---|---|---|---|---|---|
| — | — | Inventory not yet performed | — | Pending | — |

Next author review is R02 J01–J05 below.

## Subsequent autonomous integration (blocked on Phase 0)

- [x] 01 Pin baseline and capture direction: early Nysera parallel investigation, progressive threat revelation, late restrained-power reveal, locked Yigoryl ending.
- [ ] 02 Update brief.
- [ ] 03 Enrich V2 with Nysera.
- [ ] 04 Integrate threat revelation.
- [ ] 05 Refine climax.
- [ ] 06 Reconcile character/power journeys.
- [ ] 07 Reader threat journey.
- [ ] 08 Reader magic-scale journey.
- [ ] 09 Parallel thread metadata.
- [ ] 10 Reader knowledge metadata.
- [ ] 11 Apply milestone/delta/demonstration tags.
- [ ] 12 Pacing and word budget.
- [ ] 13 Visual overlays.
- [ ] 14 Cross-artifact validation.
- [ ] 15 Consolidated author review (prepare decision list; approval pending).
- [ ] 16 Promote only after approval.

Acceptance: preserve locked ending, no confirmed escape to reader, no new canon without review, distinguish demonstration from advancement, keep candidate separate from authoritative spine, minimize word growth. No prose regeneration. Record evidence and outstanding decisions here.

## R00 inventory checkpoint — 2026-12-29

Verified recursive tree (not truncated): 46 world Markdown files including 27 bios/creature profiles; six arc YAMLs; four original act YAMLs; original spine, V2 candidate, seed, brief; 14 current scene cards; book work definition, initial and scene worldstates, context selections, approvals, questions, heatmaps, schemas and journey tooling. Historical records excluded from mutation.

Prior canon verification: docs/reconciliation/anvernish-ledger.md records 55 implemented canon dispositions and independent semantic QA, with ten downstream R09 dispositions deferred. GitHub compare canon-reconciliation...main reports main 11 commits ahead, zero behind; prior canon branch is incorporated. Do not repeat world creative reconciliation. Prior QA was not exhaustive raw archive or runtime retrieval validation.

Carry forward the ten original R09 decisions by ID from the old ledger into R07, including catalog/context registration, raw-log precedence, opening worldstate stale entries, scene 135 integration, Stonehollow logistics, and temporal retrieval checks. Preserve existing panther scene and historical approvals. New scope reconciliation remains separate.

Confirmed exceptions to route:
- R01: dragon manifestations bio is already updated; candidate point 57 still uses guardian terminology (route R06). Other bios require individual review.
- R04: Nhaleth and Aldemar arc files retain full escape disclosure, ravaging, liberation and final destruction/sacrifice as Book One events; defer rather than delete.
- R02/R06: Nysera arc assumes later introduction and distrust endpoint; reconcile with new direction.
- R06: work.yaml lacks explicit new ending and points to legacy authority summaries; reconcile references and scope. Original four acts remain alongside five-act candidate.
- R06: candidate point 29 labels encounter Dreadstalker, whereas prior canon QA explicitly distinguishes Giant Panther from unapproved Dreadstalker proposal; correct in candidate after review.
- R07: prior ledger documents ten downstream dispositions not yet applied; verify current status before edits.

R00 inventory complete at artifact-family level; individual semantic reviews remain R01–R08. No new creative decisions or canon edits. Next: R01 bios, first HITL batch.

## R01 — Bio review batch 1 (implemented)
Targeted review of eight principal bios; remaining profiles not yet reviewed. No bio edits.

| ID | Existing | New scope / recommendation | Status |
|---|---|---|---|
| BIO-01 | kaelin.md ending lock and body: weak bind, final victory, Kimmi death/resurrection | Preserve as deferred material, not Book One; end with recognizing restrained demon and choosing retreat. Do not require weak bind in first encounter. | Implemented per author corrections |
| BIO-02 | kaelin.md motivation: curiosity, Kimmi, responsibility after panther | Add responsibility for Stonehollow victims as earlier emerging motivation; retain existing motives. | Implemented per author corrections |
| BIO-03 | kimmi.md and kaelin.md: choose each other at Verdant Hollow; Kimmi bio explicitly places choosing after staff gift | Retain relationship destination but move choosing before final gift, potentially first sanctuary visit or return before shudder; author to decide timing or defer commitment. | Implemented per author corrections |
| BIO-04 | kimmi.md staff weight/charging open; Yigoryl gift and song established | Lock receipt only at Book One ending; preserve future meditation/weight direction as post-book capability, no mastery or explanation at cut. | Implemented per author corrections |
| BIO-05 | nhaleth.md first fight at Underhollow, cage yanks/thrashes it back; last fight at original prison | Reconcile first encounter location and mechanism with V2 cage confrontation and Oruun-assisted retreat; recommend keep exact staging open, no mercy, demon restrained, actual escape author-only, final destruction deferred. | Implemented per author corrections |

Additional confirmed issues queued: Aldemar final act, Oruun final bind, Yigoryl exceptional communication, Sylvan reengagement, Nysera early investigative role and trust/power limits. Lizard bio already reconciled. The table records the original proposals. The author corrections below govern implementation.

### Batch 1 author decisions — 2026-12-29
- BIO-01 approved as recommended; defer final victory/bind/resurrection, no required weak bind in Book One.
- BIO-02 approved as recommended; Stonehollow responsibility accumulates with existing motives.
- BIO-03 approved with correction: remove scene timing from both bios; retain relationship characterization. Spine requirement: first grotto visit after panther, where they open to each other. Do not infer exact confession/intimacy beats.
- BIO-04 approved as recommended; receipt only at ending, future staff development preserved.
- BIO-05 approved with scope correction: staging belongs in spine, not bio. Demon is in deteriorating cage; party fights, Kaelin notices it is still bound and retreats. Oruun collapsing entrance is proposed by author as a question; recommend physical entrance collapse on Sylvan's appeal, not repair of magical binding; exact staging pending confirmation. Preserve no mercy and reader uncertainty.
- Authoring rule: bios own enduring character truth, not scene sequencing; route scene timing and battle choreography to R06, book-specific progression to journeys. Preserve deferred material separately.
All five bio decisions implemented. The later author clarification leaves the physical escape mechanism open for beats. Decision 0047 governs the confrontation location.

## Historical recovery checkpoint, 29 December 2026

Compare `git diff --name-status 8535d2f f050af8` against enrichment at 9949c8b. All 47 files inspected (3 + 7 + 2 + 9 + 13 + 13). Three decisions approved and implemented. The seven world files yield no additional decision. Five recommendations await review. Keep suspect unchanged.

### S1 and S2

- S01–S03. [Decision 0047](../docs/decisions/0047-underhollow.md) records the author correction. Leave suspect 0046, its index row and its raw log changes behind. Preserve the active raw log.
- S04. Aldemar, Nhaleth, Oruun, geography and world. The baseline's ledge became a cavern deep inside Hollow Mountain in suspect. Retain the established cavern and pillars without fixing the site. Geography, Oruun and Nhaleth now reflect S01. Aldemar and world already allow this. The encounter is at Underhollow during attempted escape. R06 must reconcile the candidate with this location. Keep recognition of restraint and retreat. R07 beats own the mechanism.
- S05. Alpine Lions, politics, geography and world. Suspect moved the existing guard duty underground. Retain independent hunters and Sanctum friendships. The species profile now includes mountains near dragon temples. No guard role.
- BIO-05 overlap. Removed forced recoil and final victory from Nhaleth's profile. Preserve the earlier original-prison battle, Aldemar breaking free and destroying Nhaleth with Sylvan and Oruun's aid beyond Book One (R04/R06). R01 remains open, including the recoil in Kimmi's profile and old ending references. Recheck affected selections in R07.

### Review proposals at 0216e34 (subsequently approved)

1. S06 (S3). Restore only the missing act-1 row with plan_id act1-failing-weave between childhood and road. Preserve existing tags and adjust order. No second cutaway. Carry into threat and reader journeys (R05).
2. S07 (S3). The compilation adds the existing interlude and prologue/five-chapter divisions. Preserve divisions as a proposal. Rebuild book1-scenes-so-far.md from current canonical prose after placement approval.
3. S08 (S4). Keep identical 135 prose. Recover the two approvals, observation, derived state and runs 180/181 with original provenance. Both approval hashes verified, observation validation returned no errors and derived state matched exactly. Run 180 hashes CRLF bytes. Preserve the draft card and disclosure constraints. Check subsequent continuity before promotion.
4. S09 (S4/S5). Preserve both 135 selections as history only. They reflect superseded location assumptions. Rebuild from current sources. Carry the road's reader-only knowledge boundary forward with 135 as provenance instead of childhood. The other twelve current selections change only input_hash. Never copy stale hashes.
5. S10 (S6). Leave thirteen history files on suspect. Each matches its baseline selection except for id, status and freshness. All thirteen baseline selections still match enrichment. Archive through normal refresh.

Validation before and after the canon edits produced the same 24 diagnostics, including missing world metadata, the missing 135 act link and Panther observation drift. Track under R07. No prose, approvals or generated selections imported in this pass.

### Recovery closed · 29 December 2026

All 47 files accounted for. S01–S03 and S06–S10 approved and implemented. S04–S05 covered by the earlier decision. No outstanding recovery decisions.

- S06–S07. Restored act membership without assigning the cavern a name. The provisional compilation contains all 14 canonical bodies verbatim, including the untitled interlude. Chapter divisions remain editorial proposals.
- S08. Recovered the exact two approval records, two execution runs, observation and derived state from f050af8. Both NDL approval checks passed for the unchanged 135 text. The observation validates and regenerates the same state. No other revision inherits approval.
- S09–S10. Preserved 135 selections as history 001/002. Rebuilt 135 and 140 selections and checked both briefs. Normal refresh archived the previous road selection as 015. No bulk import of historical selections.
- R05 requirement. Only readers see the lattice being tested. Track their growing suspicion separately from the Watch's knowledge. Preserve uncertainty about identity, repair source, location and causality.
- R07 requirement. A cutaway grants no knowledge to the patrol. Check subsequent actions, dialogue, interiority and projections against what characters could actually learn. Run `tests/architecture/test_continuity.py::test_failing_weave_is_reader_only_on_the_road` for act order, 135 provenance and the road prompt. This test passed. It cannot assess all later prose.
- [Validation backlog](../docs/reconciliation/validation-backlog.md). 24 baseline diagnostics, V22 resolved, 23 unchanged and no additions. V23–V24 remain open. Do not carry the archived Panther approvals forward.

Recovery commit 9e62201 was pushed and verified against origin/book1-integrated-enrichment.

## R01 implementation and next author review

BIO-01–04 applied to Kaelin and Kimmi following recovery. BIO-05 applied to Nhaleth in 0216e34. Preserve the following outside the active biographies.

- R02/R06. Duty expands to personal responsibility for Stonehollow's victims and eventually Avernesh. Curiosity and attachment remain. At the first post-panther grotto visit the pair begin opening up. No exact confession or intimacy is specified.
- R03/R06. End on Kimmi receiving the staff. Its song signals connection. Meditation, attunement and increasing weight develop beyond Book One. Charging mechanics remain open.
- R04/R06. At Underhollow Kaelin recognizes how much restraint remains and chooses retreat. No required weak bind. Oruun facilitates escape. Physical closure on Sylvan's appeal remains an option for beats. Keep the old weak bind, Oruun completing it, Aldemar breaking free and destroying Nhaleth with Sylvan, Kimmi dying and Aldemar restoring her, his nod and death as deferred material without assigning a book.
- R07. Rechecked 135 and refreshed 140 after the bio edits. Both briefs render. Reader boundary and two temporal classification tests passed. The broader temporal prompt test stopped on stale selection freshness. Childhood, Tavern and Ordinary Life already had stale selections in an isolated copy of 0216e34. Rebuild semantically in R07 and rerun tests/architecture/test_temporal_projection.py. This is separate from the 23 validator diagnostics.

### Batch 2 · approved and implemented, 29 December 2026

The author clarifications below supersede contrary timing in the draft arcs, four-act spine and candidate. Ten bio decisions implemented. Autonomous enrichment remains paused.

- **BIO-06 · Aldemar.** R04/R05/R06 must conceal his continued survival from the reader and protagonists throughout Book One, including the confrontation. Historical scenes may show his extraordinary abilities. The contrast between elegant weaving and distorted knots cannot establish his survival. Preserve guilt without moral culpability. No present-day captive viewpoint that identifies him.
- **BIO-07 · Oruun.** Keep his ancient power, anger at the threat of escape and independent relationship with Sylvan. R06 establishes exceptional assistance during retreat. Beats decide its form. A blocked passage supplies no evidence of magical repair.
- **BIO-08 · Sylvan.** R02 follows renewed participation through attachment to living people. She believes Nhaleth consumed her companion throughout Book One. The nature of their companionship remains open.
- **BIO-09 · Yigoryl.** Ordinary impressions, exceptional direct telepathic speech and the staff's bond with Kimmi are distinct. R06 keeps the shared apology and gift. No fixed dialogue, communication mechanism or routine access to answers. The earlier suggestion of Sylvan's visible horror remains optional staging.
- **BIO-10 · Nysera.** R02/R06 preserve her independent judgment and distrust of multi-weavers. Her investigation brings her evidence of the threat before convergence with Kaelin. Leave the initial assignment, first placement, orders to observe Kaelin and timing of convergence open. Preserve existing Distance limits. No portal shortcut to the confrontation.

**Deferred beyond Book One, no assigned volume.** Preserve the earlier release and final acts recorded above. Aldemar emerges coughing black liquid, gaunt, haunted, weak and still regal. Emotion briefly lets him weave with extraordinary brilliance. He takes the leading role alongside Sylvan against Nhaleth with Oruun's help. Discovering the truth breaks Sylvan's composure in outrage and shame. Seeing Kimmi and Kaelin's bond, Aldemar risks a final, uncertain act of restoration. The nod is for Kaelin. Aldemar dies. This does not establish resurrection as a general ability.

**Optional Nysera material.** While tracking someone, she finds people exploiting a vulnerable person they intend to kill. Discovered or trapped, she uses lethal force in defense. Keep the victim, attackers and crime unspecified. This could show her severity and conscience within the inquiry. Neither this rescue nor the old mysterious instruction to watch Kaelin determines her first assignment.

### R01 remaining profiles · review checkpoint

Batch 2 commit c42baf6 verified on origin/book1-integrated-enrichment. All 27 bio identities checked. Both 135 and 140 briefs refreshed and verified. Three targeted tests passed. Repository validation returned the same 23 open diagnostics. The older R07 freshness issue remains separate.

Screened the remaining Watch and creature profiles against the current scenes and world files. Keep the five scene-derived identities (Dain, Renn, Mara, Lissa, Tamsin) linked to the observations. Their short profiles do not warrant invented history. The dice-table positions remain open. Preserve the dragon manifestations, independent Alpine Lions, established Varkesh and three giant kinds. Keep the future Dreadstalker proposal distinct from the natural Giant Panther. Route the candidate's incorrect label to R06 and the Panther approval discrepancy to R07.

| ID | Evidence | Approved disposition |
|---|---|---|
| BIO-11 | brenna.md identifies the split lip in 120. That identification appears in revisions/001. The current prose and observation identify Brenna lacing her boot at the trough. | Preserve her glove, family and identity. Retire the split lip as current evidence without ruling out an unmentioned injury. Retain archived records and stable observation IDs. |
| BIO-12 | monsters/cavern-crawler.md and geography item 10 still question an appearance established by 170. The profile speculates about Nysera and a Power lesson. | Keep armor and vibration sense in the species profile. Recognize 170 as established, preserve a possible later armor test separately and avoid adding Nysera or Power to the mine fight. Route capability timing to R03. |
| BIO-13 | kimmi.md and magic-system.md repeat the cliff limitation from raw/decisions.md. The older spine places that episode after staff acquisition. | Keep the small costly reserve and its established failure in the deferred cliff scenario. Remove the implied Book One event from the active profile and general rules. Do not impose a later volume or revise the raw decision. |

### Batch 3 · approved and implemented

- BIO-11. Removed the split lip from Brenna's structured fact and profile. Her glove, daughter and relationships stand. Scene 190 retains her permanent death. Historical revisions and observation IDs are unchanged.
- BIO-12. Geography records the existing Stonehollow encounter in 170. The species profile owns the natural armor, vibration sensitivity, habitat and limitations. R03 may consider a later demonstration of Kaelin's Power against armor his sword could not penetrate. This is optional, requires no second Crawler fight and establishes no new capability in the mine.
- BIO-13. Kimmi's costly emergency expenditure provides limited extra strength after her lasting weave is exhausted. **Deferred, optional scenario:** in the earlier post-gift cliff sequence that expenditure cannot save her. Preserve this outcome if that scenario is revisited. No future scene or volume is required. The original raw decision remains historical evidence.

Thirteen decisions implemented. Both 135 and 140 selections were reviewed against the revised sources and refreshed through NDL. Both prompts rendered. Three targeted tests passed. The same 23 [open diagnostics](../docs/reconciliation/validation-backlog.md) remain.

### R01 closing audit · 29 December 2026

BIO-11–13 verified on origin/book1-integrated-enrichment at 35aec0f. All 27 profile IDs and types checked against their paths. Rechecked the active profiles for obsolete reveal and battle timing, assignment and romance sequencing, guard duty, the split lip, cliff and unresolved Crawler appearance. The current 170 page owns the mine encounter. Scene 190 explicitly retains Brenna's permanent death. No historical approvals, prose bodies or raw decisions changed. R01 closes at biography scope. The R07 selection backlog and Panther evidence review remain open.

## R02 · first author review · proposed

Reviewed the four protagonist arcs, design brief and candidate against the thirteen decisions. The original scenes and tracks still express earlier plans. Preserve stable IDs where meanings agree and audit act references before moving milestones. No journey edits approved by this review.

1. **J01 · Kaelin's identity.** kaelin-arc has mastery and protection tracks but no equivalent progression from social stigma to self-acceptance. Propose a separate identity track. Let him question what he was taught, recognize that the feared category includes him, and choose whom to trust with that knowledge. Accept responsibility for his conduct without a mandatory public disclosure. Candidate points 6 and 59 suggest opportunities only.
2. **J02 · Responsibility and command.** kaelin-arc protection-and-responsibility moves from chosen-duty straight to the panther. kimmi-arc courage-and-maturity centers her mortality and still relies on a staff attack and resurrection. Propose Stonehollow as Kaelin's first personal obligation beyond orders, and Brenna's loss as a test of Kimmi's responsibility for others. At Underhollow he can choose withdrawal and she can exercise command to bring others out. Her acceptance of the staff widens that duty. Keep the old battle payoff deferred.
3. **J03 · Partnership.** Both romantic-vulnerability tracks and Sylvan's scene list put the choosing after the gift. Keep the first post-panther grotto opening. Propose a brief, asymmetric hesitation before it, followed by a distinct mutual choice before Underhollow. Let the retreat test their respect for each other's judgment. No mandatory confession, physical sequence or additional scene.
4. **J04 · Sylvan.** Keep buried grief, old fear and growing-attachment from guilt-and-forgiveness. Propose that she goes beyond accepting practical help by letting the others share a decision she would have made alone. Preserve her mistaken belief. Defer discovery, absolution and self-forgiveness together for R04.
5. **J05 · Nysera.** acknowledged-cooperation currently ends with unresolved personal distrust. Propose an independent evidence baseline before convergence, then cooperation from shared interests, then a consequential choice to rely on Kaelin's judgment despite uncertainty about his power. Preserve Accord loyalty and independent scrutiny. Initial assignment and exact proof remain open.

Five proposals pending. Reconcile both scene summaries and milestones after decisions. R03 owns capability progression, R04 historical and antagonist payoffs, R05 reader knowledge, R06 placement and R07 downstream checks.
