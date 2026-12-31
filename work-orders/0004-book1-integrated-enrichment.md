# Book One integrated enrichment execution plan

Resume from the [collaborative roadmap](#collaborative-roadmap). Earlier checkpoints preserve the decisions made at each stage.

Baseline main: c65124481a6835a4c0a551780b0f06467d3c1ef4. Actual Git tag creation is unavailable through the connector; baseline branch baseline/book1-pre-enrichment-2026-12-28 preserves the commit. Work branch: book1-integrated-enrichment. No merge before author review.

## Phase 0 — Canon and Book One scope reconciliation (HITL prerequisite)

Status: R00–R05 and suspect recovery complete. R06 is in progress. Autonomous enrichment remains paused until author approval of this phase. Preserve lifetime character truth and post–Book One material without assigning deferred events to Book Two.

| Pass | Scope | Status |
|---|---|---|
| R00 | Repository inventory; verify prior world canon reconciliation and application | Complete (inventory-level) |
| R01 | Character bios: Kaelin, Kimmi, Sylvan, Nysera, Aldemar, Nhaleth, Aurex/Vael/Solis, Yigoryl, Oruun, supporting cast | Complete |
| R02 | Emotional, identity, responsibility and relationship journeys | Complete |
| R03 | Power journeys and Book One capability ceilings | Complete |
| R04 | Antagonist and historical journeys; defer liberation, destruction and sacrifice | Complete |
| R05 | World, threat and reader knowledge journeys | Complete |
| R06 | Book/work definition, narrative brief, original spine, V2 and act definitions | In progress |
| R07 | Cross-artifact verification: scene cards, beats, prose, world-state snapshots, tags, heatmaps, visualizations, schemas, tooling, instructions and roadmap | Pending |

### Execution checklist
- [x] R00 Inventory actual paths and dependencies; verify prior world decisions against current files; report exceptions only.
- [x] R01 Reconcile bios against latest canon and scope; preserve lifetime facts.
- [x] R02 Reconcile emotional/relationship/identity/responsibility milestones and destinations.
- [x] R03 Reconcile power milestones, demonstrations and end-of-book ceilings; staff received, not mastered.
- [x] R04 Reconcile Nhaleth and Aldemar tracks; actual escape author-only; preserve later material.
- [x] R05 Reconcile world and reader journeys; distinguish truth, character knowledge, reader knowledge and inference.
- [ ] R06 Reconcile book definition, brief, spine and acts; preserve V2 as candidate until approved.
- [ ] R07 Classify downstream artifacts retain/revise/relocate/defer/regenerate; preserve valid historical snapshots and existing prose; check generic NDL remains book-agnostic.
- [ ] R08 Final cross-artifact validation and author approval to resume autonomous enrichment.

### HITL protocol
For each pass, inspect actual files before presenting findings. Use stable finding IDs, existing → new canon → recommendation, affected paths and status. Present manageable batches with counts (identified, approved, applied, outstanding); do not invent totals before audit. Record author decisions, apply approved changes on the working branch, commit and record evidence. Do not reopen settled canon absent a concrete conflict. No merge or promotion without approval.

### Decision ledger
| Finding | Pass | Existing / new canon / recommendation | Author decision | Status | Evidence |
|---|---|---|---|---|---|
| — | — | Inventory not yet performed | — | Pending | — |

R04 review follows below.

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

## R02 · approved and implemented, 29 December 2026

J01–J05 were approved with clarifications. Updated the four draft profiles of development in the spine folder, including their legacy scene summaries. These are logical changes, not a request for one scene per milestone. Keep act associations and exact timing for spine integration. No act tags or prose changed.

1. **J01 · Kaelin.** The new internal track `multi-weaver-identity` distinguishes questioning received beliefs, personal recognition, selective disclosure and self-acceptance from access, control and technique. No public declaration required.
2. **J02 · Shared responsibility.** Stonehollow makes Kaelin personally answerable beyond his orders and brings Kimmi's obligations to civilians and soldiers into focus. Her grief for Brenna establishes no command error or culpability. Underhollow tests both characters' judgment. Responsibility ultimately extends beyond the Watch.
3. **J03 · Partnership.** Preserve familiarity, humor and attraction through brief hesitation. In the panther crisis Kimmi grasps the depth of Kaelin's attachment. The first post-panther grotto visit is their emotional opening. The earlier proposal to fix commitment before Underhollow is superseded. Keep the form, timing and placement of mutual commitment flexible.
4. **J04 · Sylvan.** Keep `guilt-and-forgiveness` as a stable reference. Participation in other people's lives and willingness to share judgment are the Book One destination. Her guilt and belief that Aldemar is gone remain.
5. **J05 · Nysera.** She gathers independent evidence before convergence. Cooperation and respect are intermediate changes. Trust in Kaelin personally coexists with independent scrutiny of his power and loyalty to the Accord. No fixed mission, report or trust demonstration.

### Deferred milestones and verification

The pre-review records are preserved at 35aec0f. These five local IDs no longer belong to active Book One tracks. None were referenced by act tags. Keep them available for later development without assigning a volume.

- Kaelin `ancient-binding-attempt`. Recognition of restraint in Book One demonstrates perception. Preserve the weak attempt and Oruun's completion separately.
- Kimmi `first-staff-channel`. Preserve a possible earlier demonstration against an aberrant creature and the later deliberate channel that weakens Nhaleth. Her commitment can focus her efforts without supplying limitless power. Book One ends on receipt.
- Sylvan `final-battle-nature-mastery`, `aldemar-absolution` and `self-forgiveness`. Preserve the joint victory, discovery of his survival, his reassurance and the beginning of forgiveness without erasing grief. R04 must align historical and antagonist tracks.

The four schemas and live journey projection pass. The journey tests check stable milestones, the actual Panther link and whether projection preserves approved Childhood prose. The separate whole-repository check still fails on the same 23 [open diagnostics](../docs/reconciliation/validation-backlog.md). R03 owns remaining capability ceilings. R05 and R06 own reader disclosure and overlay placement.

## R03 · capability review, 29 December 2026

R02 verified on origin/book1-integrated-enrichment at 5493654. Journey tests returned 13 passes and the separate repository baseline failure. The final four arc schemas passed, with 87 milestones and zero projection diagnostics. Repository validation matched the 23 remaining diagnostics exactly.

### Established limits

- Kaelin's practiced Time and weave-sight precede Stonehollow. Changing Sylvan's existing weave saves Kimmi without granting him independent Vitality or Nature. His identity development is tracked separately. Recognition at Underhollow demonstrates existing perception.
- Kimmi already has unusual strength, endurance and healing. Awakening permits deliberate development. The emergency reserve remains small and costly. Receipt of the staff ends Book One.
- Nysera starts with shimmer and trained martial skills. A blink actually moves her. Full portals and group transportation remain beyond this book.
- Sylvan's Nature track reveals existing mastery. Underhollow offers less living material than forest. R06 and the beats must establish which resources are present before relying on them. No new control over bare rock or loss of innate skill. Aldemar's historic displays belong in R04.

### Approved and implemented · four decisions

1. **PWR-01.** Before confronting Nhaleth, Kaelin integrates Time and Power in one weave. He has incomplete control. Keep focused discharge experimental. Neither reliable repetition nor a compound attack at Underhollow is required. Preserve the gulf between Kaelin, historical Aldemar and Nhaleth even under restraint.
2. **PWR-02.** Kaelin observes, coaches and experiments with Kimmi. She makes her own deliberate adjustments. The intervention in Sylvan's weave proves something extraordinary is possible. Its mechanism, repeatability and further applications remain unresolved. No mandated failed test.
3. **PWR-03.** Kimmi's exceptional strength, resilience and accelerated healing predate awakening. Significant gains outstrip support before she learns to reinforce her body. No fixed injury, durability or healing thresholds. Keep the old hour-scale scratch example and extreme cutting resistance as possible later developments only. End on staff receipt and connection.
4. **PWR-04.** Shimmer is established. Nysera achieves short combat relocation with concentration, fatigue and vulnerability still relevant. Defer sustained chaining, extended relocation, carrying others and portals. Preserve other undeveloped Distance concepts as proposals.

Sylvan and historical Aldemar use the existing discovery track kind. Their mastery is established. The change is in what readers appreciate. All tracks retain their identifiers. R05 should distinguish demonstrations from advances in reader-facing magic scale. R06 determines the forms and placements, with no new required scenes or techniques. Preserve optional demonstrations from 2c7ccfa as possibilities only.

## R04 historical and antagonist journeys

R03 published and verified at fcb234a. R04 applies the approved cutoff to aldemar-arc.yaml and nhaleth-arc.yaml. The historical rift cuts on the hand and horror. Sylvan believes Aldemar was consumed. His captivity and Nhaleth’s escape after the party withdraws remain private author knowledge. R05 should audit reader and character disclosure separately. R06 must reconcile older act and spine proposals before placement.

### Deferred material

Complete prior versions remain in both arc files at fcb234a. No later volume is assigned.

- Nhaleth — retain devastation (attack on defenders or settlement aftermath), returns-to-the-cage (lure to the original prison, possible Kaelin bait and Oruun completing the attempt) and severed-knots (Aldemar’s elegant counterwork without establishing a universal solution). Older erosion, digging, recoil and laughter details remain archived proposals.
- Aldemar — retain liberation (breaking free and coughing up black liquid), cathartic-destruction (joint destruction with Sylvan instead of renewed imprisonment) and one-last-uncertain-act (nod to Kaelin, “I hope this helps.”, restoring Kimmi without establishing general resurrection, dying before confirmation or self-forgiveness).

### Approved historical decisions

- HIST-01 Develop Aldemar’s personality, warmth and relationship with Sylvan independently of his established mastery. Separate scenes are possible. Preserve the optional giant encounter and established rift. The spine determines count and placement.
- HIST-02 Conceal his survival and struggle throughout Book One. Defer viewpoints implying another consciousness. Assess ambiguous external effects cumulatively for accidental disclosure.
- HIST-03 Nhaleth recognizes Kaelin’s multi-weaver potential at Underhollow. Unusual interest may be visible. Its meaning, host replacement, transfer and Aldemar connection stay private. Execution belongs to the spine, cards and beats.

## R05 knowledge and disclosure

Audit author truth, individual knowledge, reader evidence and inference separately. Carry forward the approved R04 boundaries, the reader-only lattice glimpse in 135, and the distinction between mastery and discovery. Track discrepancies for R06 and R07 without rewriting prose or observations.

### Approved KNOW-01 through KNOW-05

- KNOW-01 and KNOW-02. Scene 135 links threat and reader discovery separately. Track regional suspicion without giving investigators the cutaway or treating a territorial crawler attack as proof.
- KNOW-03. Kaelin’s discovery track separates evidence, naming and consequences for each observer. R06 should associate milestones only where supported. R07 should check each character’s evidence against the card and prose.
- KNOW-04. Sylvan speaks from sincere belief. Protect Aldemar’s survival across all viewpoints.
- KNOW-05. Escape is author truth. Preserve strong reader suspicion and distinct character limits through the gift. Neither Sylvan nor Yigoryl automatically knows the full cause.

## R06 integrated spine — SPN-01 through SPN-05 approved

The working spine and five draft acts now use V2’s structure. Keep the original V2 candidate for comparison. The pre-integration plans at 5272046 preserve superseded alternatives including the interior viewpoint, dispatch, ravaging, staff bite, cliff and later battle. No volume is assigned to deferred events. Keep the original prison distinct from Underhollow. R04 and R05 govern disclosure.

- SPN-01. Working boundaries, titles, scene counts and lengths remain flexible. Keep historical plan IDs stable across act moves. Act II provisionally starts at scene 150. Only the act links change on cards 150 through 190. The alternative rift row represents the same interlude.
- SPN-02. Keep the opening intact. Brenna helps Renn and holds the crawler while Kaelin times his defense to her spear. The exhausted soldiers’ exchanges and watch arrangements make them individuals. The protagonists’ shared memories, practiced trust and concern already support the Panther’s emotional stakes. No additional scene or 37,000-word target.
- SPN-03. This supersedes the December geography placing the waterfall grotto inside Verdant Hollow. Preserve Sylvan’s residence in the Hollow. Personal recovery and emotional opening at the grotto precede the first visit to Yigoryl. Return after defeat. Only the ending grants the staff and connection. No prescribed love scene or fixed travel distances.
- SPN-04. Timberfall is an established logging community on the outer Elderwood with Stonehollow trade. Verify travel and a distinct contribution before committing page space. No invented crisis.
- SPN-05. Nysera’s Accord investigation develops her evidence and judgment before convergence. The assignment, introduction, possible rescue and timing remain open.

R07 must review downstream scene references and the held selections. Current 135 and 140 selections retain the road and Stonehollow sources at integrated points 7 and 10. Preserve historical selections and approval provenance.

### SPN-06 through SPN-10 approved and reconciled

- SPN-06 and SPN-07. The Sanctum anchors Act IV. Give ordinary life, humor and intimacy space alongside the threat. Kimmi pursues her own relationships and discoveries. No chapter quota or new required encounter.
- SPN-08. Separate lived history, fragmentary records, cultural memory and Sylvan’s belief. Protect Aldemar’s survival and internal struggle.
- SPN-09. The children’s chamber reveals the scale of lost knowledge. Preserve earned, incomplete integration. The manifestations observe sparingly and never disclose their origin, judge or instruct formally.
- SPN-10 supersedes the earlier open recoil question. Sylvan investigates a disturbance. Nhaleth recognizes her and reaches Underhollow from the distant prison. Oruun resists. Kaelin recognizes the scale of restraint and initiates retreat. Oruun seals the entrance and the existing binding draws Nhaleth back. Containment succeeds once more. After the return to refuge, Nhaleth renews his efforts and escapes off page. End immediately at the shudder, reaction and sorrowful staff gift. Exact evidence, routes and execution stay open.

### R06 checkpoint for standalone author review

Read [Book One as a story](../docs/reconciliation/book-one-story-review.md) before detailed overlay work. The last section is private author context. Review the remaining structural findings below. Timberfall remains conditional. SD-02 removes the obsolete timing exclusion from the meeting note while preserving the milestone link.

The five acts, six arcs and spine pass schema and sequence checks. Journey tags unchanged. Both active contexts refreshed and archived. 22 focused tests passed. Full validation retains the 21 header issues and both Panther observation discrepancies. No prose or approvals changed. R06 stays in review. No autonomous enrichment or comprehensive tagging before author review.

### Collaborative spine design · 30 December 2026

[SD-01 in the author decision log](../domain/anvernish/raw/decisions.md) resolves motivation for the Sanctum at spine level. The unexplained rescue, the pair’s questions and Sylvan’s renewed investment lead to her decision. Sylvan leaves temporarily after arrival. The first Yigoryl visit remains flexible. See the [standalone review](../docs/reconciliation/book-one-story-review.md).

SD-02 resolved at spine level · 30 December 2026

Option A retains the Timberfall headquarters and training grounds. The regional inspection becomes an investigation before Kaelin becomes a second concern. Each switch changes understanding, objective or risk assessment. Keep the report unplaced and the meeting flexible. See the author decision log and standalone review. No comprehensive tagging or enrichment.

### SD-03 and SD-04 resolved at spine level · 30 December 2026

The journey from Elderwood to the Ashen Peaks can cover real distance with selective narrative attention. The Sanctum is a major stay. The [standalone story](../docs/reconciliation/book-one-story-review.md) illustrates the alternation of ordinary pleasure and reader-only dread. Scene 135 already establishes deliberate testing, stretch and repair. Later glimpses must change the evidence. The existing threat and reader tracks gain pressure-escalates and diminishing-margin without new scene associations. Preserve the full appearance and Kaelin’s recognition at Underhollow. No historical interlude placement approved here.

[Decision 0048](../docs/decisions/0048-kimmi-initial-strength.md) records the separate author decision superseding the pre-awakening strength comparisons. R07 author review remains required for the cow in 100 and the trough in 145. Include dependent cards, observations and references such as the road card in 140. Do not reinterpret historical approvals or use unreviewed demonstrations to raise the new baseline. Childhood athleticism, accelerated healing, resilience and the later Vitality progression remain.

**Opening composition integrated.** [Review the active cards next](#comprehensive-narrative-development). Keep individual enrichment and scene execution paused.

### SD-06 · Opening narrative and protagonist establishment — resolved at planning level

A Morning by the Water is approved as a concept. The [105 draft card](../domain/anvernish/book1/scenes/105-a-morning-by-the-water/scene.yaml) and Act I plan place Kaelin’s morning between 100 and 110. Await card review before expanding to beats, intensity or prose. The [107 draft card](../domain/anvernish/book1/scenes/107-the-training-grounds/scene.yaml) follows 105 before the tavern. It reinforces practiced combat Time and gives Brenna an independent contribution. Both new cards await review. Exact adjacency remains flexible. Opening integration complete.

R07 should review the held contexts against renumbered spine points from the tavern onward, including the older tavern anonymity assumptions. Keep archival records intact. The two active selections follow their original source points under the new numbering.

[SD-06 review](../docs/reconciliation/sd-06-opening-review.md) closes the five planning findings under [0049](../docs/decisions/0049-kimmi-opening-strength.md). Carry the five page differences into R07. No new prose approvals.

### LI-03/04 · Planning integrated

See the [idea register](../docs/reconciliation/literary-ideas.md). Carry the command sequence and limited reconnaissance into later revisions of 180 and 190. Preserve the private recovery close, anonymous hunt in 185 and Panther outcomes.

### LI-05 · Planning integrated

Carry Sylvan's recognition into the grotto card when developed. Keep her investigative motive hidden in 185 and preserve the ending of 190. The precise trigger and timing of suspicion remain open.

### LI-06/07 · Planning integrated

Review [300](../domain/anvernish/book1/scenes/300-the-alpine-lions/scene.yaml) and [310](../domain/anvernish/book1/scenes/310-how-long-little-one/scene.yaml) before detailed execution. Wings Above the Peaks belongs on the ascent. Remembered Joy stays within Sylvan's present perspective. Preserve both before her departure.

### LI-02 · Planning integrated

Review 106 and 108 before detailed execution. Preserve Brenna's limited viewpoint and the unanswered question until 180. Carry the gore and cleaning reveal into later page revisions of 170 and 180. Check possession and disclosure in intervening scenes during R07. LI-09 was deferred at this checkpoint and resolved in the roadmap below.

## Collaborative roadmap

Start with the first unchecked item. Record the outcome and link the evidence here as each item closes. Reuse completed work from earlier checkpoints. These passes organize the remaining author-led work across R06 and R07. R08 still requires final validation and author approval before autonomous enrichment resumes.

### Finish collaborative spine design

Use [integrate-literary-idea](../.cursor/skills/integrate-literary-idea/SKILL.md) to work through each choice with the author. Record the decision, including any deliberate deferral, and reconcile approved changes before the whole-book review.

- [x] **LI-09 · Concealed multi-weaving.** [Decision 0050 and clarification](../docs/decisions/0050-kaelin-early-multi-weaving.md) supersede both the Time-only limit and Power's fixed ordinal. Kaelin has used Power individually for trivial effects. His first successful combined weave joins Time and Power at the Sanctum. Preserve his mistaken self-assessment, Kimmi's confidence and the distinct Panther intervention. During R07 check the held scene contexts, particularly 130, 170, 180 and 190, against the revised opening and disclosure boundaries.
- [x] **LI-08 · Cold-open orientation.** [Author approved v1](../domain/anvernish/raw/decisions.md#li-08--cold-open-orientation). Canonical prose identifies the dragon, planet and sun. Both names, motive and future remain open. Review the refreshed observation separately.
- [x] **SD-05 · Historical interludes.** [Integrated](../docs/reconciliation/sd-05-historical-interludes.md). The apple returns before the bridge ending.

### Comprehensive narrative development

During this review, pause discretionary enrichment. Capture new ideas in the [register](../docs/reconciliation/literary-ideas.md) for later discussion. Address problems that materially affect the review as they arise. Recount the live plans and journeys when needed.

- [x] [Working structure and production scope](../domain/anvernish/raw/decisions.md#opening-structure-and-first-manuscript-milestone). Act I ends at 150. Act II runs from 160 through 190. Act III continues immediately.
- [x] [Reader outcomes](../domain/anvernish/book1/spine/narrative-design-brief.md#opening-reader-exit-criteria) and [COMP-01–10](../domain/anvernish/raw/decisions.md#comp-01-through-comp-10--opening-composition) integrated. The two deferred memories stay outside the reading sequence.
- [ ] Review five cards at a time in act order, starting with 000, 100, 105, 106-the-commission and 106-veiled-accord-inspection. Then 107–120, 130–150, 160–182 and 185–210. Review proposed viewpoints, milestones and space before execution. The commission and inspection share prefix 106. Use full IDs and act order. Scope for the historical Rift remains unset pending an appropriate historical baseline. Keep existing 180 prose and beats intact pending review of the split. Do not count them twice.

The first manuscript milestone covers I, II and the opening of III through Kimmi’s survival, the contrast in recovery, Sylvan’s astonishment and acknowledgment of Brenna’s death. Stop before extended experimentation, deeper romantic development and the Sanctum decision. This is a review point within the grotto material. No scene break required.

1. [ ] **Review the adventure.** Compare the [standalone review](../docs/reconciliation/book-one-story-review.md) with the spine in detail through that milestone and at high level thereafter. Allow merging, embedding, relocation, compression or deferral. Protect sustained adventure and distinguish viewpoint changes within an event from switching storylines. Test the first sight and departure cuts. Assess whether the Sanctum sustains its allocation through changing choices, relationships and pressure. The provisional 32–43k opening estimate and 25–35k Sanctum estimate are planning hypotheses only.
2. [ ] **Assess structure and pacing.** Use [assess-narrative-spine](../.cursor/skills/assess-narrative-spine/SKILL.md) and [earned-plot](../.cursor/skills/earned-plot/SKILL.md) where causality is doubtful. Deliver a prioritized assessment with provisional act lengths, pacing risks, thread switches, Nysera's convergence, romance, historical disclosures, escalating dread, climax and payoffs. Distinguish planned coverage from measured prose. Agree on structural changes before mapping.
3. [ ] **Map journeys to the spine.** Generate the interactive journey overlay from the current book. Review every milestone for gaps, rushed development, long absences, overlap and premature knowledge. Distinguish demonstrations from advancement. Agree on placement ranges, existing associations and intentional deferrals. Keep broad placements provisional until scenes exist.
4. [ ] **Develop individual scenes.** Expand broad movements, especially Acts III–V, with [author-book](../.cursor/skills/author-book/SKILL.md) and [specify-scene](../.cursor/skills/specify-scene/SKILL.md) as appropriate. Give each proposed scene a purpose and stable plan ID. Assign justified journey tags on act rows and regenerate the overlay. Finish when the author has reviewed the sequence and the remaining unmapped milestones are explained.
5. [ ] **Reconcile scene readiness.** For R07, compare cards, beats, heatmaps, prose, observations, worldstate, disclosure and context against the approved plan. Deliver retain, revise, relocate, defer or regenerate recommendations and reconcile the [validation backlog](../docs/reconciliation/validation-backlog.md) against current diagnostics. Preserve approved pages and provenance. Review consequential changes with the author and document remaining blockers before R08.
