---
name: assess-narrative-spine
description: Independently assess a novel, series volume, act, or story event spine against ten narrative dimensions using its world, character arcs, reader journey, promises and milestones. Use for structural reviews, plot diagnosis, journey overlays, narrative assurance, developmental outline critique, readiness for scene decomposition, and targeted reassessment of revised spines.
disable-model-invocation: true
---

# Narrative Spine Assessment

Evaluate the author's proposed story, not your preferred replacement. Diagnose before proposing revisions. Do not silently modify canon, journeys, scene cards, prose, or source files. Separate structural defects from taste and optional enhancement.

## NDL integration

Read `AGENTS.md`, `docs/journeys.md`, and the requested work's current `spine/spine.yaml`, act plans and arc files. Resolve logical IDs using `python -m ndl resolve --id <id>` and retrieve only relevant supporting world, biography, reader-question, or scene artifacts. For spine points without stable IDs, cite the spine artifact ID plus point order/title; for act slots cite `plan_id` and any linked `scene_id`. Respect the book-order spine and act order; distinguish chronological fictional events from narrative disclosure order.

Use `python -m ndl journey-overlay --work <work-id> --json` if available to inspect existing placements and diagnostics. Use canonical act-row `journey_tags`, including `delta`, `reinforce`, and `texture` roles; distinguish alternatives, unmapped milestones, and accepted planning intent from observed or approved canon. Do not write back generated overlays or invent tag bindings. Unplaced milestones are normal in an early draft. Use the linked full scene card as authoritative for its literary fields when present.

This is a pre-prose, book/act-level assurance skill distinct from `evaluate-narrative-logic` and other scene-level evaluators. Run on demand before scene decomposition or after substantive spine changes. Save a new dated plain-text report under the requested work's `feedback/` directory (e.g. `spine-assessment-YYYY-MM-DD.txt`; add a revision suffix if occupied), following the existing feedback location. Use plain text/Markdown formatting in the report body, not a scene-specific literary-evaluation front matter or invented schema. Include baseline paths/version and status "advisory, not canon"; preserve earlier reports. If the author explicitly requests chat-only review, return it without a repository write. Do not make approvals or regenerate anything. Do not run source changes in the same assessment pass.

## 1. Establish the review baseline

- Identify scope (act, book, series), intended audience, genre, tone, core story promise, and draft/version.
- Locate and read the actual current spine and available authoritative sources: world rules/geography/timeline, character bios and journeys, antagonist plan, reader journey, thematic promises, locked events, narrative acceptance criteria (NACs), and relevant scenes if supplied. Prefer current project artifacts over recollection.
- Inventory sources and report gaps, conflicting versions, and assumptions. Preserve event IDs and source references. Never manufacture missing canon. If the spine is absent, request it; if supporting sources are missing, perform a bounded assessment and mark affected findings provisional.
- Build an ordered event map with event/ID, cause, decision/actor, consequence, conflict/stakes, relevant journey milestone/delta, reader knowledge, and setup/payoff relationships. Distinguish an actual change from a demonstration of a previously established trait or capability. Do not invent events to fill the map.
- Track fictional truth, author knowledge, and reader knowledge separately. An unrevealed fact is not necessarily a plot hole.

## 2. Perform independent review passes

Read [the ten-dimension rubric](references/rubric.md) and use every dimension unless the user narrows scope. Review each independently before synthesizing; avoid letting the first diagnosis bias subsequent passes.

For a full assessment, when subagents are available and permitted, assign disjoint groups of dimensions to fresh reviewers. Give them the same source snapshot, scope and rubric, not your own tentative conclusions. Each supplies grounded findings independently. If delegation is unavailable, run distinct passes yourself and label the result a single-agent review. Do not claim independent reviewer agreement without actual separate reviews.

For each dimension:
- Apply the diagnostic questions and seek evidence both for and against a suspected weakness.
- Identify the specific event IDs or source locations supporting the assessment.
- Use status: **Sound**, **Concern**, **Structural defect**, **Insufficient evidence**, or **Not applicable** (explain why).
- Give a short rationale, including uncertainty. Absence from a sparse outline is not proof of absence from the eventual manuscript.
- Distinguish verified contradiction, plausible risk, open creative choice, and subjective preference.
- Do not enforce a formula, prescribed beat count, standardized climax percentage, or equal spacing unless the author requires it.

## 3. Cross-check and synthesize

- Trace cause-and-effect and decision chains end to end. Check chronology, travel, knowledge and capability prerequisites, antagonistic pressure, and intended consequences.
- Overlay the story spine with character, reader, relationship, antagonist, capability and other supplied journeys. Show milestone/delta positions and extended gaps, simultaneous changes, missing prerequisites, premature payoffs, and unsupported reversals. Use a concise matrix or timeline; identify unplaced milestones explicitly.
- Cross-check findings across dimensions; merge duplicates and explain tradeoffs (e.g., a stronger early reveal may increase momentum but weaken mystery).
- Prioritize by likely reader impact, scope, downstream rework, and confidence. Do not conflate a preference with a blocker. Do not average ordinal labels into a misleading numerical score.
- Use full-spine context even for a localized change: test consequences on adjacent events and later payoffs. Do not demand equal importance or presence for all characters across all sections.

## 4. Return an actionable assessment

Produce the following, scaled to the user's scope:

1. **Executive verdict**: What works, main risks, confidence, and readiness for scene decomposition (ready / ready with reservations / revise first / insufficient evidence).
2. **Source baseline**: artifacts/versions, review scope, missing context and review method.
3. **Dimension scorecard**: all ten dimensions (or requested subset), status, rationale, evidence, and finding IDs.
4. **Spine/journey overlay**: event rows or timeline, important milestones/deltas, reader knowledge changes, setups/payoffs, and unresolved gaps.
5. **Prioritized findings**: ID, dimension(s), classification, severity (blocker/high/medium/low), confidence (high/medium/low), evidence, narrative consequence, and possible remedies. Include material counterevidence. For important findings offer minimal-change and alternative options if both are viable, explain tradeoffs, and flag downstream impacts. Keep recommendations separate from canon.
6. **Author decisions and reassessment**: distinguish required decisions from optional enhancements. Give precise acceptance checks or candidate narrative acceptance criteria (NACs) for approved future changes; distinguish outcomes readers must experience from author-only truth. Identify what to reassess after each change.
7. **Limits**: do not promise commercial success or actual reader response. Recommend later manuscript-level review and external reader validation where appropriate.

Never alter source material during assessment. On reassessment, use prior findings for comparison and mark fixed, improved, unchanged, new, or regressed with evidence. Escalate unresolved canon conflicts and major creative decisions to the author. If asked to implement approved changes, use a separate authoring pass, make only authorized changes under NDL governance, and then reassess impacted dimensions and journeys.
