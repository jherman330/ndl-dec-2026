# Cold-open authoring experiment

Do not run this experiment until the author has reviewed the assembled brief.

## Candidates

- A: Natural conversational creative direction.
- B: Refactored minimal NDL brief from `python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open`.
- C: Previous full NDL authoring context, preserved in `domain/anvernish/book1/archive/pre-separation/`.

## Controls

Use the same model and generation settings. Use a fresh context for each candidate. Do not include pass-one or pass-two prose. Preserve each candidate and its exact input.

## Judgment

Compare blind, in both orders. Assess literary quality, naturalness, narrative adherence, imagery, voice, and unnecessary repetition. Do not select or approve a candidate automatically. Schema validity is not literary success.

## Command

```text
python -m ndl brief --scene domain/anvernish/book1/scenes/000-cold-open
```
