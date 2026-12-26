---
name: evaluate-narrative-logic
description: Audit original scene prose for behavioral and causal continuity, including what characters should reasonably do or react to given their established knowledge, capabilities, motives, relationships, and circumstances. Required in every full literary scene evaluation, including quiet scenes without combat.
disable-model-invocation: true
---

# Evaluate narrative logic and behavioral continuity

Ask whether events and outcomes make sense given what the people in the story know, can do, want, and have experienced at that moment. Check both actions and consequential omissions. This is an informed evaluator, not a blind reader, a prose-quality reviewer, a rewrite, or a mechanical continuity checker.

## Inputs

Resolve the scene and read the current canonical prose first. Then read its scene card, beats, directly relevant earlier prose (including setups and the immediate predecessor), applicable character and entity bios, world/magic/geography rules, and resolved incoming world state (`python -m ndl worldstate --scene <scene-id> --when before`). Consult a relevant later written scene only to check an established follow-through or a payoff; label its evidence separately. Retrieve only the sources necessary for each claim. Distinguish approved or otherwise applicable fictional truth, draft assumptions, author-only knowledge, character knowledge at that moment, and reader knowledge. Do not give a character future knowledge or abilities. Do not treat a stale observation or a future plan as proof of what has already happened.

## Audit

Trace consequential events in order. For each affected person or entity, reconstruct its situation immediately before and after the event: position, condition, goals, knowledge, relationships, resources, capabilities, limits, pressure, and available time. Ask what responses are reasonably available and whether the page supports the observed response or nonresponse. Pay particular attention to:

- **Behavioral consistency:** Do actions and inactions follow established temperament, motivation, duty, relationships, training, and emotional state?
- **Capability utilization:** Are relevant established abilities, resources, skills, and tools considered when they would materially change the outcome? If unused, is there a credible constraint, cost, ignorance, or deliberate decision?
- **Reaction completeness:** Do meaningful discoveries, injuries, losses, surprises, requests, promises, and other events prompt proportionate physical, emotional, verbal, or practical responses? Check for missing responses, not only incorrect ones. Trace setups to the appropriate later opportunity for payoff.
- **Decision competence:** Do characters take reasonable precautions, ask relevant questions, adapt to new information, coordinate, and make decisions commensurate with their experience? A mistake can be intentional; a flaw is not a license for arbitrary incompetence.
- **Physical continuity:** Track position, time, travel, injuries, fatigue, equipment, environmental constraints, and ownership when they affect actions or outcomes.
- **Knowledge consistency:** Does each character act on information they could actually possess, and respond to consequential new knowledge without unexplained forgetting?
- **Causal plausibility:** Can the reader follow the chain from cause to action to consequence? Are required outcomes earned by choices, capabilities, and constraints rather than convenient omissions? Check rescue, departure, arrival, and aftermath logic as well as quiet scenes.

Check alternative plausible explanations before raising a finding. A surprising choice, imperfect judgment, grief, shock, implicit routine action, deliberate mystery, limited POV, or a response intentionally deferred to a later scene is not automatically a defect. Do not demand explicit narration of every reasonable action or make characters omniscient or optimal. Read the full relevant exchange and downstream written payoff before alleging silence. If author truth is missing, identify the author-level question without demanding the answer be revealed to the reader. If the source is missing or ambiguous, state insufficient evidence rather than inventing a rule. Treat an omission as consequential only if its absence materially affects causality, credibility, character integrity, or payoff.

Boundary: `evaluate-canon` checks contradictions of established truth, and `evaluate-combat` checks fight staging and outcome. Record overlapping findings where they explain a behavioral or causal failure, but mark the overlap for synthesis; do not count it twice.

## Output

Write a new informed `literary-evaluation` artifact using `schemas/literary-evaluation.schema.json`, skill `evaluate-narrative-logic`, skill_version "1", rubric `narrative-logic.v1`, scope `scene`, and the current normalized prose SHA-256. Use the scene's `evaluations/` directory, first file `<slug>-evaluate-narrative-logic.md`; never overwrite earlier reports. Follow `docs/literary-evaluation.md` for identity and locators. Use the existing schema categories (e.g. character_inconsistency, continuity_defect, magical_inconsistency, open_question, editorial_preference, positive_observation), severity, confidence, and basis. Keep scores optional; do not create an arbitrary aggregate or manufacture findings.

For each finding include:
- affected character/event and relevant dimension;
- exact quoted prose anchor and source of the established expectation (path/id and applicable fact), or the actual setup and missing response interval for omissions;
- expected versus observed behavior, plausible alternative explanation and why it does or does not resolve the concern;
- severity, confidence, reader impact, and smallest suggested remedy if one is warranted.

Distinguish confirmed contradiction, credible logic/omission concern, unresolved author question, and optional preference. Use prose in the report to summarize these distinctions; use only existing schema fields in front matter. Preserve positive examples and say when no material issue is found. Report unread or unavailable evidence and avoid severity inflation. Do not rewrite prose, alter canon, change beats, approve observations, or modify world state. Only recommend changes for author review.

## Calibration examples

- A soldier who knows a friend is badly injured and has time and supplies but never acknowledges or helps them: investigate missing reaction; check shock, triage, immediate danger, and later care before judging.
- A powerful tracker arrives too late: if limits, distance, or distraction explain it in author truth, no defect; if unknown, raise an author-level question, not a demand for premature exposition.
- A character has a useful power but cannot apply it under fatigue, distance, or time constraints that are established on the page or in applicable canon: positive causal continuity, not a forgotten capability.
- A promised message has no payoff by the next meaningful opportunity: check later prose before identifying an omission. If deliberately deferred, record the open obligation rather than calling it a contradiction.
