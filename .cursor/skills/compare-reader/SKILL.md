---
name: compare-reader
description: Compare a blind-reader report with the scene's intended reader learning and reader wonder. Use only after the blind-reader file exists. Identifies communicated intent, missed intent, unintended revelation, and unproductive confusion.
disable-model-invocation: true
---

# Compare reader and card

Read the blind-reader evaluation first. Then read the scene card. Do not revise the blind-reader file.

Write `domain/<world>/book1/evaluations/<slug>-compare-reader.md`.

For each item in `reader_learning`, `reader_wonder`, and `withhold`, record whether the blind report shows it, misses it, or contradicts it. A withheld fact that the blind reader now knows is an unintended revelation. Confusion the card did not ask for is a finding. A question the card wanted is not confusion.

Do not treat a missing paraphrase of the card as a miss when the blind reader reached the same understanding from the events.

Simulated reading is a hypothesis, not a human beta read.
