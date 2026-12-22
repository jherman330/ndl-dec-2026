---
name: capture-beats
description: Capture, discuss, or propose beats for one scene. Default mode is capture of the author's informal description. Do not invent events, motives, or reader outcomes.
disable-model-invocation: true
---

# Capture beats

## Modes

- Capture is the default. Structure the author's creative decisions. Do not add events.
- Collaborative discusses and proposes possibilities. Keep suggestions separate from accepted decisions.
- Autonomous generates proposed beats only when the author explicitly asks. Proposed beats stay `proposed` until the author accepts them.

## Write

Write `domain/<world>/book1/scenes/<slug>/beats.yaml`, linked both ways to the scene. The logical id remains `domain/<world>/book1/beats/<slug>`.

A simple beat needs only `id`, `order`, `beat_type`, and `action`. Add participants, information, character emotional change, or state change only when that information is distinct and necessary.

Beats record fictional events. Name what actually happens, including truths the reader is not yet meant to know. Do not obscure a beat because `reader_withhold` keeps that truth off the page. Reader learning, reader wonder, reader withhold, and literary intent belong on the scene. Tension and emotional intensity belong on the heatmap. Do not write what the reader should feel. Do not instruct the prose to explain an absence.

If the beats name people, places, factions, creatures, or other identifiable entities, propose updates to the scene `cast` and `dependencies` for author review. Keep incidental invention available. Do not require a biography for every named extra. Do not silently rewrite other creative fields.

Use the author's wording when it already names the event. Do not expand a short progression into an exhaustive specification.

## Done

Validate. Stop. Do not write prose.
