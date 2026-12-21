# Decisions

Each entry: the decision, the alternatives, the author's reasoning, and what evidence would change it.
Reasoning fields marked _(author)_ are for Jin Lin to fill in their own words.

## D1. Inconsistent power and FLOPS definitions: normalise where possible, always caveat (2026-12-21)
- Alternatives: refuse to compare; answer with caveat only; normalise silently.
- Decision: normalise to a common basis where the sources allow it (dense not sparse FLOPS, per-chip not
  per-board/superchip power), compute in code, and state the caveat and the basis in every answer.
  Where normalisation is impossible (e.g. only a system-level power figure exists), say so instead of guessing.
- Reasoning: _(author)_
- Would change if: _(author)_

## D2. Gold set: Claude drafts candidates, author shortlists and labels (2026-12-21)
- Candidates in `docs/gold-candidates.md`. Gold answers are filled from the pinned corpus, not from model memory.
- Shortlist (2026-12-21): 86 of 90 kept. Dropped #3, #4, #10, #66. Edited #7 and #13 so the model variant and
  dense/sparse basis are explicit (author's rule: a numeric question must pin down what is being measured).
- Split: stratified by type, seed 20261221, 44 dev / 42 test, in `eval/questions.jsonl`. Test items are frozen:
  not used for prompt or retrieval tuning.

## D3. Corpus: all public AI accelerators, including startups (2026-12-21)
- NVIDIA, AMD, Intel Gaudi, Google TPU, AWS Trainium/Inferentia, Cerebras, Groq, SambaNova, Rebellions,
  FuriosaAI, Qualcomm Cloud AI, and similar. Public documents only.
- Consequence: architectures differ wildly (wafer-scale, SRAM-only, dataflow). "Per chip" and "memory capacity"
  stop meaning the same thing across vendors, which makes the definitional-trap questions richer.
- Reasoning: _(author)_

## D4. Answering model: run both local (M4, 32 GB) and API, report both (2026-12-21)

## D5. Success bar (2026-12-21)
- >= 90% numeric accuracy on the frozen test set, and 0 confident wrong answers on should-refuse items.

## D6. Prediction before measuring: C beats B on all-chip questions, conditional on extraction accuracy (2026-12-21)
- Prediction (recorded before any code): C wins clearly on rank/filter/"best under X W" questions, roughly ties B on
  single lookups, loses slightly on prose. The author's condition: this only holds if the extracted spec table is
  correct, so extraction accuracy is a first-class metric, measured field by field against a hand-checked sample,
  and reported next to the end-to-end numbers. C is not assumed correct; it has to earn it.
- See the explanation in `docs/design.md` section 3.

## D7. Source tiers: vendor documents plus vendor-authored papers (2026-12-21)
- Alternatives: vendor documents only (more questions become "not stated"); also third-party press/analyst
  spec sheets (more coverage, conflicting and sometimes wrong numbers).
- Decision: tier 1 = the vendor's own web pages, datasheets, whitepapers and press releases; tier 2 = papers and
  conference slides written by the vendor (e.g. Hot Chips). No third-party sources. Answers state the tier of every
  number they use.
- Why it mattered: vendor pages omit facts the question set relies on (Groq SRAM size; NVIDIA publishes B200 figures
  only per 8-GPU system), and Groq's product briefs and ISCA paper now return 404 on groq.com.
- Correction (same day): Cerebras's "250 petaflops" (chip page) vs "125 petaflops" (WSE-3 press release) is not a
  contradiction. The chip page now describes a newer part, the WSE-3 Turbo (in the CS-4); the CS-3 datasheet
  confirms WSE-3 = 125 PF FP16, *sparse*. Still a trap: a retriever that matches "WSE-3" will pull both.
- Reasoning: _(author)_
