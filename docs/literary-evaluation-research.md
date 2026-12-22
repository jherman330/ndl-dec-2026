# Literary evaluation research

Accessed 21 December 2026. Verified findings are marked. Proposals are marked as ours.

## Sources

### EQ-Bench Creative Writing Benchmark v3

- URL: https://github.com/EQ-bench/creative-writing-bench
- Type: open-source benchmark
- Files inspected: `data/creative_writing_criteria.txt`, `data/negative_criteria.txt`, `data/creative_writing_judging_prompt.txt`, repository README via search index
- Verified: the judge scores a piece on named criteria, uses a 0-20 scale, and excludes a criterion that does not apply, including dialogue when the piece has none. Negative criteria include purple prose, tell-don't-show, weak dialogue, and unearned transformation. The README describes rubric scoring plus pairwise comparison, and names length, position, verbosity, and poetic-incoherence bias.
- License: GitHub API returned `license: null`. `LICENSE` on `main` returned 404. Longform sibling repository states MIT. Creative-writing-bench license is unverified.
- Reuse: conceptual only. Do not copy the criteria files or prompts into this repository.
- Applicability: supports not-applicable scores, separate negative criteria, and pairwise comparison. Does not supply our scene-intent or canon checks.

### EQ-Bench Longform Writing Benchmark

- URL: https://github.com/EQ-bench/longform-writing-bench
- Type: open-source benchmark
- Files inspected: README
- Verified: chapters are judged separately, then the full story is judged. Chapter scores are weighted equally. README states MIT.
- Reuse: conceptual. Scene evaluation stays separate from any later book-level judgment.
- License: README says MIT. LICENSE file was not separately fetched.

### Judgemark v2.1

- URLs: https://github.com/EQ-bench/Judgemark-v2 , https://eqbench.com/judgemark-v2.html
- Type: judge benchmark
- Files inspected: README, leaderboard explanation
- Verified: a judge is scored for stability across iterations, separability of writing quality, and correlation with human preference. The published score weights separability most heavily. README states MIT. The leaderboard page says book-club debate often harms judging, and judges do better with fewer context distractors.
- Reuse: calibration should test stability, discrimination, and agreement. A strong writer is not assumed to be a strong judge.
- Limitation: leaderboard numbers are a snapshot of the page on the access date.

### LitBench

- URLs: https://aclanthology.org/2026.eacl-long.362/ , https://arxiv.org/abs/2507.00769 , https://github.com/drfein/LitBench , https://litbench.vercel.app/
- Type: paper, dataset, reward-model training code
- Files inspected: ACL PDF text
- Verified from the paper: 43,827 training pairs and a 2,480-pair test set from Reddit r/WritingPrompts. Strongest reported off-the-shelf judge, Claude-3.7-Sonnet, reached 73% agreement with the paper's human-preference labels. Trained Bradley-Terry and generative reward models reached 78%. The paper reports a length bias before correction, with 65.25% of chosen responses longer. The paper's stated limitation is that upvotes are a noisy proxy and collapse creative quality onto one axis. Stories average about 550 words.
- License: project pages claim MIT. `LICENSE` on the repository `main` branch returned 404. Claim unverified by file inspection.
- Reuse: do not import the Reddit stories. Do not treat one LLM preference as literary truth. Pairwise tests must control length and order.
- Applicability: short prompt-stories are not Book One scenes. The reliability finding still applies.

### Writing-Bench

- URL: https://github.com/tommoa/writing-bench
- Type: open-source pairwise benchmark
- Files inspected: README
- Verified: models write, critique, and revise. A judge makes pairwise comparisons. The README says the judge randomizes position. Ratings use Whole History Rating with confidence intervals.
- License: not verified in this pass.
- Reuse: conceptual. Blind order, ties, and uncertainty. Do not vendor the code.

### Public agent skills

- haowjy/creative-writing-skills `story-review`: separates reader simulation from analytical critique, and separates editorial levels.
- Andreaelmat/manuscript-lab: separates a factual problem from an interpretation, and checks quotations against the text.
- Hosein-Abdollahi/narrative-resonance-critic: pairs close reading with countable measurements, and treats detectors as over-flagging.
- leapwithluvi/storycraft-skills: a 40-vector score. Not reused. A single board score would collapse the concerns this framework keeps apart.
- Licenses of these skill repositories were not verified. No skill text was copied.

### Commercial tools

- ProWritingAid public pages describe chapter critique, plot, character, manuscript analysis, and a virtual beta reader. They say the tool does not replace a human editor.
- Fictionary public pages describe scene-level story elements and a story-arc view.
- AutoCrit is described by secondary pages as line-level reports. Those secondary pages are unverified product documentation.
- Reuse: none. They confirm that line quality, structure, and reader experience are different reports.

### Craft practice

- Our proposal, informed by developmental editing practice: causality, agency, viewpoint, promise and payoff, and earned outcomes are editorial questions. They are not prose-quality scores.
- Anvernish voice remains `domain/anvernish/voice.md`. Author preference is not a universal rubric.

## Architectural implications

- Keep heatmap presence, prose quality, intent, reader experience, and canon as separate results.
- Require evidence. Allow not applicable.
- Do not average unrelated scores.
- Isolate the blind reader from the scene card.
- Compare candidates in both orders.
- Calibrate with clean controls and planted defects.
- Propose `fantasy.v2` for wonder, intimacy, and discovery. Do not change `fantasy.v1`.
- Add a new artifact type. Do not break the existing `evaluation` schema used by the Homeland study.
