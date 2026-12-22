---
name: compare-reader
description: Compare a blind-reader report with the scene's intended reader learning, reader wonder, and reader withhold. Use only after the blind-reader file exists. Identifies communicated intent, missed intent, unintended revelation, excessive obscurity, and unproductive confusion.
disable-model-invocation: true
---

# Compare reader and card

Read the blind-reader evaluation first. Then read the scene card. Do not revise the blind-reader file.

Write `domain/<world>/book1/evaluations/<slug>-compare-reader.md`.

For each item in `reader_learning`, `reader_wonder`, `reader_withhold`, and `withhold`, record whether the blind report shows it, misses it, or contradicts it.

- Premature disclosure: a withheld fact that the blind reader now knows as explicit page statement.
- Appropriate inference: the blind reader infers a withheld truth from the events. That is not automatically a failure.
- Excessive obscurity: the blind reader cannot form the intended wonder or inference because the page hid too much.
- Confusion the card did not ask for is a finding. A question the card wanted is not confusion.

Do not treat a missing paraphrase of the card as a miss when the blind reader reached the same understanding from the events.

Simulated reading is a hypothesis, not a human beta read.
