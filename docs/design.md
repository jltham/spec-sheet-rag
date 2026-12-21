# Design (draft for review)

## 1. What it answers

Questions an infra buyer or ML engineer actually asks when comparing accelerators:

| Type | Example | Why it is hard |
|---|---|---|
| Lookup | "HBM bandwidth of MI325X?" | Number lives in a table, often in an image or footnote |
| Compare | "H200 vs Gaudi 3 BF16 dense TFLOPS" | Two documents, two table layouts |
| Derived | "FP8 TFLOPS per watt, chips under 700 W" | Unit + definition normalisation, arithmetic, filtering |
| Definitional trap | "B200 FP4 PFLOPS?" | Vendor headline is with sparsity; dense is a footnote |
| Benchmark | "Best MLPerf Llama-2-70B offline tokens/s per accelerator" | Per-system results must be divided per chip; divisions/scenarios matter |
| Should refuse | "Gaudi 3 power draw on Llama-70B decode" | Not in the corpus. The right answer is "not stated", not a guess |

## 2. Corpus (proposal, public only)

- Vendor datasheets / product briefs: NVIDIA (H100, H200, B200/GB200), AMD Instinct (MI300X, MI325X, MI355X),
  Intel Gaudi 3, Google TPU (public spec pages), AWS Trainium/Inferentia, plus 1-2 startups.
- MLPerf Inference results (latest 2 rounds) from the MLCommons GitHub results CSVs, not scraped HTML.
- 3-5 vendor whitepapers / architecture docs for definitions (sparsity, power envelopes).
- Target size: ~40-80 documents. Small enough to hand-label, big enough that retrieval is not trivial.
- Every file pinned by URL + SHA256 + retrieval date in `corpus/manifest.csv`. Documents change; answers must cite a version.

## 3. Architecture options (to be measured, not assumed)

- **A. Plain RAG baseline**: fixed-size chunks, dense embeddings, top-k, LLM answers with citations.
- **B. Structure-aware RAG**: page/table-aware parsing, tables serialised row-by-row with header context, hybrid
  BM25 + dense with reciprocal rank fusion, optional reranker.
- **C. RAG + extracted spec table**: an offline extraction pass builds a normalised `specs` table
  (chip, metric, precision, sparsity flag, value, unit, power definition, source page). Numeric/derived questions go
  to the table via a tool call; prose questions go to B. Arithmetic is done in code, never by the model.

### B vs C in one example

*"Which chip has the best dense FP8 TFLOPS per watt under 700 W?"*

- **B** retrieves the top 5-10 chunks and asks the model to work it out. To answer correctly it would need the
  FP8 row *and* the power row for every chip in the corpus (15+ chips, 30+ chunks), so some chips are simply never
  seen. The model then divides numbers in its head and has to notice which figures are sparse.
- **C** has already turned every datasheet into rows like
  `(chip, metric=fp8_tflops, sparsity=dense, value, unit, power_basis=TBP, source=doc p.3)`.
  The question becomes a filter + division in code over *all* chips, and the model only writes the answer and cites
  the rows. The normalisation policy (decision D1) lives in code where it can be tested.

What C costs: an extraction step that can be wrong silently and confidently (one misread table cell poisons every
answer that uses it), a schema that must anticipate the metrics people ask about, and no help on prose questions
("what does Groq mean by deterministic execution?"). So the extraction gets its own eval: field-level accuracy
against a hand-checked sample.

Expected pattern: C wins clearly on questions that need **every** chip (rank, filter, "best under X W"), roughly ties
on single lookups, and B wins or ties on prose/definition questions. The router that decides table vs text is a new
failure point.

## 4. Eval design

**Gold set**: ~80 questions, written *before* the system is built, split dev (40) / frozen test (40).
Each item: question, type, gold answer (value + unit + tolerance, or "should refuse"), gold source (doc + page),
notes on any definitional caveat that a correct answer must mention.

**Retrieval metrics** (per architecture, per chunking): recall@5 / recall@10 on gold pages, MRR.

**Answer metrics** (deterministic where possible):
- Numeric accuracy: parsed value within tolerance after unit normalisation.
- Citation precision: the cited page actually contains the number (checked by string/number match, not a judge).
- Caveat recall: answer mentions the required caveat (sparsity, power definition) when one exists.
- Refusal: precision and recall on should-refuse items. A wrong confident answer scores worse than a refusal.
- An LLM judge is used only for free-text items, and is calibrated against the author's hand labels on a subset
  (report agreement, not just the judge's scores).

**Comparisons reported**: A vs B vs C; fixed vs table-aware chunking; dense vs BM25 vs hybrid; local vs API generator.
Plus one documented real failure with its root cause.

## 5. Constraints

- Dev machine: Apple M4, 32 GB. Local embeddings and a local 7-14B generator are feasible via MLX / llama.cpp.
- Public data only. Nothing from the author's employer or any work benchmark.

## 6. Open decisions

Tracked in `docs/decisions.md` once the author answers them.
