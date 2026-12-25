# NDL Roadmap

This is a living list of priorities and potential enhancements, not blanket authorization to implement them. Work orders define actionable implementation scope. Evaluate deferred items before adding architecture.

## Immediate priority — P0

- Close the Stonehollow continuity correction using the existing approval lifecycle; validate and commit.
- Implement [NDL-004 — Prose Organization and Editorial Revisions](work-orders/0004-prose-organization-and-editorial-revisions.md), including the dedicated revise-prose skill, before completing Act I prose.
- Continue NDL-003 journey integration into scene cards, beats and heatmaps; pilot editorial revision on Road to Stonehollow after its specification updates. Preserve effective existing prose, then generate remaining Act I scenes and review the continuous manuscript.

## Post-Scene Delta Manifest and Author Review — High, next engineering priority after Act I

Do not interrupt Act I generation or editorial review. Define a scoped work order after Act I is complete; this roadmap entry is not implementation authorization.

Objective: immediately after each prose generation or revision, present an author-facing manifest of meaningful observed changes against prior authoritative state and planned scene intent. The author should be able to spot unintended changes (for example, Kimmi losing a leg) without inspecting technical artifacts.

- Surface proposed changes to bios, world/geography, magic, temporal worldstate, relationships, character and reader knowledge, journeys, and narrative continuity. Show subject, previous state, observed change, affected artifact/domain, classification, and concise prose evidence.
- Distinguish planned realized deltas, emergent potentially valuable deltas, unexpected material changes, missing planned deltas, and demonstrations/reinforcement without state advancement. Preserve uncertainty and author/character/reader knowledge boundaries.
- Separate enduring bio/world enrichments from transient state (injury, gear, location, fatigue). Prioritize material exceptions over routine detail; retain evidence and source prose revision/hash.
- Support author acceptance, rejection, or prose revision using existing approval workflows. Rejecting an observation does not erase a contradictory event from prose; flag manuscript/state inconsistency and reobserve revised prose before authoritative projection. Do not silently approve canon.
- Evaluate existing observations, enrichment, contribution journal, journey realization and state projection first. Prefer a review projection over new persistence or schema changes. Consolidate overlapping roadmap investigations where appropriate.
- Pilot on actual Act I scenes, especially the panther encounter, and assess completeness, false positives, missing milestones, author usability, and downstream continuity. This is also a control for later sequential/autonomous generation.

## Authoring Context Quality and Execution Provenance — High, deferred evaluation

Defer implementation until Act I is complete. This item is not authorization to change architecture, skills, schemas, or current Act I prose.

Objective: appropriately weighted, traceable authoring context that preserves creative latitude.

Preserve the existing separation of fictional truth, literary intent, reader learning, beats, heatmap, and knowledge boundaries. Investigate existing capabilities before proposing solutions. Do not presume that semantic deduplication, new schemas, new skills, or additional infrastructure are necessary.

### Youth Flashback investigation — captured findings

Scene `145-youth-flashback` supplied the first concrete case. The author liked the generated prose and did not request revision. Kimmi's physical attraction to Kaelin is expressed repeatedly on that page, including a recurring shoulder image. Repetition is not assumed to be a literary defect. The friends' recognition of the crush is a specified payoff and can require the interest to remain visible.

Observed evidence:

- The assembled novelist brief restated the same attraction intent across the relationship projection, a scene-projection block, literary intent, reader learning, reader wonder, beat 4, beat 6, and a withhold constraint.
- The example "broad shoulders" appeared three times in that brief, each time as an illustration rather than a locked youth appearance fact.
- Only beat 4 required Kimmi to flirt and privately notice Kaelin. Beat 5 required him to leave without settling whether he understood. Beat 6 required the friends to recognize the crush. Beats 1 through 3 did not mention attraction.
- The novelist received heatmap scores and emphasis glosses, including intimacy 6 and character revelation 8. Heatmap rationales did not enter the brief. The brief also said the scores were literary guidance, not quotas.
- Journey tags and milestone text did not enter `python -m ndl brief`.
- Raw biography files did not reach the novelist. The selected projection did. That projection kept adult casual encounters and later private romantic depth out of the youth scope, and said youth appearance was not locked.
- Voice guidance in the same brief said that once an idea is established, avoid repeatedly explaining or reinforcing it.
- The write-scene run recorded that the novelist received only the creative prompt, and that a Cursor subagent still inherited runtime context.
- The brief assembler treats scene `summary` as navigation metadata, yet the stored selection's scene projection restated that summary, including the shoulder example.

Inferred causation, not established fact:

- Stacked restatement may have made attraction read as a scene-wide obligation rather than one beat.
- The repeated shoulder example may have made that image the most available concrete realization.
- High revelation and intimacy scores may have encouraged making the romantic interest unmistakable. They do not, by themselves, require repeated physical noticing.
- Journey placement is a weak explanation for this page, because those tags were not in the supplied novelist context.
- Later returns to the same shoulders, and the closing restatement of wanting, are better explained as novelist execution than as a beat requirement. Some of that recurrence also serves comic recognition.

These inferences remain hypotheses until later investigation and comparative generation can test them.

### Deferred investigation questions

Evaluate these with existing brief assembly, context selection, inspect output, run records, and manuscript evidence before proposing any change:

- Semantic amplification: whether distinct layers that share one concrete example cause the novelist to treat restatement as extra emphasis.
- Context proportionality: whether the delivered brief weights fictional truth, literary intent, reader learning, beats, heatmap, and constraints in proportion to their separate jobs.
- Exact authoring input retention: whether a generation pass can later recover the exact brief, selection, and other inputs that reached the novelist.
- Novelist runtime context isolation: whether inherited conversation, workspace, or review context can contaminate a supposedly brief-only writing call, and how existing run records already report that limitation.
- Deliberate journey intent delivery: whether accepted or proposed journey tags should ever reach novelist context, and if so how they remain planning intent rather than extra beats or canon.
- Comparative generation experiments: whether later controlled regenerations, using existing workflows, can distinguish specification effects from novelist choice. Do not regenerate approved or author-liked Act I prose for this evaluation unless the author later asks.
- Context freshness after presentation-order change: stored context selections currently become stale only when their inventory `input_hash` changes. After Youth Flashback was inserted between childhood and the Stonehollow approach, Scene 150's selection remained marked fresh even though its projection still treated childhood as the previous presented scene and omitted the youth memory. Later specification edits did stale Scenes 160 and 170. Evaluate whether presentation-order changes, newly approved intervening scenes, and newly approved observations should invalidate downstream selections even when a scene's own card hash is unchanged. Do not implement this during Act I completion.

This item should not block completion of Act I.

### Stale worldstate entries and journey-context delivery — deferred engineering

Recorded 24 December 2026 during Scene 190 generation. This item is not authorization to change architecture, schemas, worldstate records, or current Act I prose.

Authoritative narrative continuity for Scene 190 is: the party is in Stonehollow; Kimmi carries the sound shield from the mine aftermath; the lost mine sword is not restored; she obtains an ordinary replacement sword from the Stonehollow Watch before departure as a scene event. Overnight recovery follows the locked Scene 190 specification.

Deferred stale resolved-state entries, left unrepaired:

- `domain/anvernish/world/bios/kimmi` / `possessions` / `borrowed-kit` still records Kimmi carrying another soldier's large shield and a heavy pack identified as the big lad's kit. Later approved state records the sound-shield exchange and, after the mine, dagger and shield.
- `domain/anvernish/world/politics#2-the-watch` / `location` / `current` still records the returning watch gathered at the tavern in Highmere. Later approved Kimmi location places this party in Stonehollow.

Deferred journey-context delivery limitation:

- Journey tags on the Act One panther row remain planning intent. Arc files are not inventoried as selectable sources. `python -m ndl brief` includes the act premise and does not deliver those tags or milestone texts. Spine point-8 currently carries the locked panther direction in the Scene 190 selection.

Evaluate these with existing worldstate resolution, brief assembly, and journey projection before proposing any change. Do not implement this during Act I completion.

## Observation quality and literary continuity

### Journey realization observation — High, deferred evaluation

Compare planned journey intent with realized prose and evidence-backed observations. Distinguish actual milestone/delta, reinforcement of an existing capability or disposition, and emotional texture. Do not treat every demonstration as a worldstate change or infer motives unsupported by prose and established context. Evaluate whether the existing observation contract and skills can represent this before proposing schema or code changes. Pilot against actual Act I scenes, including Kimmi lifting the occupied bench (strength reinforcement, not advancement) and her confident humor. Assess coverage, accuracy, evidence quality and usefulness for author review and later context assembly.

### Incidental detail persistence — High, deferred evaluation

Evaluate retention and later retrieval of narratively useful personal details, relationships, promises, habits, objects and small world facts. The tavern scene provides a concrete test: Brenna's daughter starts at the tailor's tomorrow and Kimmi expresses willingness to visit. A later natural callback could enrich literary continuity. Preserve source evidence, temporal scope, identity, character knowledge and uncertainty. Distinguish scene-specific facts from general canon; avoid indiscriminate extraction, duplicate facts and forced callbacks. Omission does not imply termination. Inspect existing enrichment, contribution journal and temporal projection before changing them. Test whether a later relevant scene receives concise, useful context without unrelated detail.

### Observation and projection efficiency — Medium, deferred evaluation

Review actual observation artifacts and the context delivered to the novelist. The tavern observation repeats identities and facts across events, immediate continuity, reader revelations, enrichment, character information and notes. Some repetition is appropriate because sections have distinct responsibilities. Measure relevance, duplication, evidence quality, context size and preservation of author/character/reader knowledge distinctions. Verify identity mappings against established context rather than treating inference as explicit prose evidence. Optimize projected context before considering observation schema changes; retain provenance and meaningful distinctions.

These three items should not block NDL-004 or completion of Act I. Evaluate them with real manuscript evidence and existing mechanisms before authorizing implementation.

## Act I editorial pass — deferred manuscript notes

These notes are for the final Act I editorial pass. They are not authorization to revise current prose.

- Youth geography: childhood places the schoolhouse a few miles from Highmere. The Youth Flashback page places Highmere's walls as a rumor on the southern horizon, too far to see. The settlement name remains open. Do not lock a distance until that pass.
- Mine testimony: Scene 160 records Dain's directions as "Old tally room. First left off the cartway. There's a door." Scene 170 says "Dain had said three steps." Preserve both pages until the editorial pass decides whether the testimony should match.

## Other previously discussed candidates — pending reconciliation

- Human-in-the-loop interaction guidance: evaluate whether existing skills, global guidance or a dedicated skill best balances creative autonomy and meaningful author decisions.
- Narrative journey overlay usability: evaluate a simpler act-focused composition view while retaining diagnostics.
- Authoring specification discipline, character combat identity and combat literary guidance.
- Word budgets, pacing and selective compression.
- Sequential manuscript generation (proposed NDL-005): evaluate after generation and revision workflows are proven; assess run-local continuity and observation/enrichment between scenes.

This initial roadmap is not an exhaustive reconciliation of all historical planning discussions.
