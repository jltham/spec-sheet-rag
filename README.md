# spec-sheet-rag

A question-answering analyst over **public** AI accelerator datasheets, MLPerf results and vendor whitepapers.
Example: *"Which chip has the best FP8 throughput per watt under 700 W?"*

The interesting part is not the chatbot. It is whether the answers are **right**, **cited**, and **honest when the
sources disagree or don't say**. Numeric tables, unit conversion, inconsistent vendor definitions (sparse vs dense
FLOPS, TDP vs board power vs module power) and refusing when unsure are the deliberate hard parts.

Status: scoping. See [docs/design.md](docs/design.md) for the proposed scope, eval design and the open decisions.

- `docs/design.md` — scope, architecture options, eval design
- `docs/decisions.md` — decisions and the reasoning behind them (written by the author)
- `docs/ai-log.md` — curated log of where AI was used, what was kept, what was rejected and why
