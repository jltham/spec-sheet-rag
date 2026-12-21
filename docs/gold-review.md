# Gold answers: review sheet

Draft answers for all 86 questions are in `eval/questions.jsonl` (fields `status`, `gold_answer`, `gold_sources`,
`gold_value`, `required_caveat`). They were written from the pinned corpus only. For direct-lookup answers, the gold number was checked automatically
against the cited page text; the AMD tables were also checked against the rendered PDF pages. MLPerf answers are
computed from `corpus/derived/mlperf.csv`. Everything else still needs your check.

Status mix: answer 35, derived 19, partial 10, refuse 22.

## Needs your call (19)

| id | split | question | draft answer | your call |
|---|---|---|---|---|
| q006 | dev | What memory type and capacity does the Qualcomm Cloud AI 100 Ultra use? | 128 GB of on-card LPDDR4x DRAM at 548 GB/s (the brief writes it as 'LPR4x'), plus 576 MB on-die SRAM. Not HBM. | Brief spells the memory type 'LPR4x'; I read it as LPDDR4x. Confirm you accept that reading. |
| q007 | test | What is the peak dense BF16 matrix-engine throughput of the Intel Gaudi 3 OAM accelerator? | 1,835 TFLOPS BF16 matrix (MME). Gaudi 3 has no sparsity figure, so this is the dense number. Vector BF16 is only 28.7 TFLOPS. | Only source is Intel's Hot Chips 2024 slides (tier 2). The Gaudi 3 PCIe brief gives no TFLOPS. |
| q012 | dev | How many SN40L RDUs are in a SambaNova node, and how much memory per node? | The corpus describes a SambaRack, not a 'node': 16 SN40L RDUs per rack, each with 520 MB SRAM, 64 GB HBM and 256 GB DDR; 1 TB total RDU HBM per rack. | Question says 'node'; corpus only has rack. Rewrite question to 'rack', or keep as premise-correction? |
| q014 | dev | What is the PCIe generation and lane count on the Qualcomm Cloud AI 100? | Corpus only covers the Cloud AI 100 Ultra: PCIe Gen 4, 16 lanes. The original Cloud AI 100 is not in the corpus. | Question names 'Cloud AI 100', corpus has only the Ultra. Rename the question to Ultra? |
| q020 | dev | Which accelerators use HBM3E? | H200 (HBM3e), B200 (DGX B200: HBM3e), GB200 (HBM3E), AMD MI325X, MI350X, MI355X (HBM3E). MI300X uses HBM3; Gaudi 3 HBM2e; Furiosa HBM3; Rubin HBM4. TPU and Trainium2 pages do not state the HBM generation. | Exhaustive-list question: scoring will need per-item recall. OK? |
| q021 | dev | Compare the on-chip memory of Groq LPU and Cerebras WSE-3. | Cerebras WSE-3: 44 GB on-chip SRAM. Groq LPU: 220 MB SRAM (Groq Hot Chips 34 slides, 2022). WSE-3 has ~200x more, but it is a whole wafer, not a chip of comparable size. | Groq's own slides say 220 MB; the 230 MB widely quoted elsewhere is not in the corpus. |
| q023 | test | Compare scale-up interconnect technologies of NVIDIA, AMD and Intel accelerators. | NVIDIA: NVLink (900 GB/s per H100/H200 GPU; 1.8 TB/s per Blackwell GPU, 5th gen, via NVLink Switch). AMD: Infinity Fabric links (7x128 GB/s on MI300X/MI325X, 7x144 GB/s on MI350X/MI355X), 8 GPUs on a UBB. Intel Gaudi 3: integrated Ethernet RoCE (24x200GbE on OAM); PCIe card uses a top board giving 900 GB/s across 4 cards. | Free-text: will need judge or rubric. |
| q026 | test | Which chip has the best dense FP8 TFLOPS per watt among chips with TDP <= 700 W? | H100 NVL: ~1,670 dense FP8 TFLOPS (3,341 sparse / 2) at 400 W max TDP = ~4.2 TFLOPS/W (4.8 at its 350 W floor). Then Furiosa RNGD 512/180 = 2.84, H100 SXM 1,979/700 = 2.83, H200 SXM 2.83, H200 NVL 1,670/600 = 2.78. Excluded: >700 W chips (MI300X 750 W, Gaudi 3 OAM 900 W), chips with no FP8 (Qualcomm, Rebellions, Groq), chips with no published power (TPU, Trainium2), and Gaudi 3 PCIe (600 W but no FP8 figure for the card). | The headline question. Winner hinges on (a) the derived dense rule for Hopper and (b) whether a 350-400 W configurable TDP counts at 400 W. Agree with both choices? |
| q033 | dev | How many Groq LPUs are needed to hold 70B parameters in FP8 entirely in SRAM? | 70x10^9 bytes / 220 MB = ~318.2, so 319 LPUs. But Groq's slides list INT8 and FP16 for the matrix unit, not FP8; at INT8 (also 1 byte) the count is the same, at FP16 it is 637. Ignores activations/KV cache. | Premise partly false (FP8). Keep as derived with caveat, or re-label as trap? |
| q051 | test | Which vendors submitted MLPerf Inference results on Llama 2 70B in the latest round? | Accelerator vendors: NVIDIA, AMD, Intel (Arc Pro GPUs). Submitting organisations (18): AMD, ASUSTeK, Cisco, CoreWeave, Dell, Dell_AMD, Fujitsu, GigaComputing, HPE, Intel, Inventec, MiTAC, NVIDIA, Oracle, Orrick Industries LLC, Quanta Cloud Technology, Supermicro, VibeHPC. | 'Vendors' is ambiguous (chip vendor vs submitter). Pick one, or require both? |
| q054 | test | What is the difference between MLPerf "available" and "preview" categories? | Definitions aren't in the corpus. The summaries only carry the labels (available, preview, and 'rdi' in v6.1). | Add the MLPerf rules doc to the corpus, or keep as refusal? |
| q056 | dev | Which submission used the fewest accelerators to exceed X tokens/s on Llama 2 70B? | With X = 100,000 tokens/s (Offline, closed, v6.1): 8 accelerators: Oracle 8x GB300 (132,253) and NVIDIA 8x GB300 (131,464); 8x B300 systems also clear it. | Your shortlist kept a literal 'X'. I set X = 100,000 tokens/s. OK? |
| q060 | dev | What does NVIDIA mean by "2:4 structured sparsity"? | The corpus never defines 2:4 structured sparsity. It only states that dense = 1/2 of the sparse figure (Blackwell pages). | Add an NVIDIA sparsity whitepaper (tier 1) or keep as refusal? |
| q065 | dev | What is the difference between TDP and TBP in AMD's documentation? | AMD's documents in the corpus use 'Maximum TBP' but never define TBP or contrast it with TDP. | Directly relevant to your D1 power rule. Add an AMD definitions source, or keep as refusal? |
| q068 | test | How does the Furiosa TCP architecture differ from a GPU? | The corpus names the Tensor Contraction Processor (TCP) and says it is purpose-built for inference, but gives little architectural detail on how it differs from a GPU. | Thin evidence. Keep, or drop? |
| q075 | dev | What will the next NVIDIA GPU's memory be? | Unannounced products aren't in the corpus. But the corpus does include NVIDIA's announced Rubin GPU: 288 GB HBM4, 22 TB/s (preliminary). | 'Next GPU' is now partly answerable (Rubin is on the HGX page). Keep as refusal-with-correction? |
| q086 | dev | Which vendors publish INT8 but not FP8 figures? | Qualcomm (INT8 only), Rebellions ATOM-Max (FP16, INT8, INT4), Groq (INT8 and FP16 in 2022 slides). Google is inconsistent: the v6e page lists only BF16 and INT8, while the TPU7x page gives v6e an FP8 figure (918). | Google's two pages disagree about v6e FP8. Good trap. Keep? |
| q088 | test | NVIDIA quotes "TFLOPS"; AMD quotes "TFLOPs". Same thing? | Same unit (floating-point operations per second). Spelling only. But note the H200 page labels INT8 as 'TFLOPS', which is wrong (integer ops are TOPS). | Low stakes; you kept it. The H200 INT8 label error makes it more interesting. |
| q089 | dev | Under 400 W, which accelerator has the most memory bandwidth? | H100 NVL: 3.9 TB/s at a configurable 350-400 W TDP. If 'under 400 W' is strict and the card is run at 400 W, it doesn't qualify, and the answer is Furiosa RNGD (1.5 TB/s, 180 W). | Boundary case on purpose. Which reading do you want as gold: H100 NVL (can be configured below 400 W) or Furiosa? |

## Things the corpus taught us (write-up material)

- **Table layout breaks naive extraction.** AMD datasheets put dense and sparse values in two columns under one header
  ('with sparsity'); flattened text yields 10 numbers in column order, so a chunk-level reader can easily take the sparse
  value as dense. Checked against the rendered PDF pages.
- **NVIDIA states the dense = 1/2 sparse rule only for Blackwell.** Hopper pages just say 'with sparsity'. Every dense
  Hopper number in the gold set is therefore *derived*, which is a D1 decision you should own.
- **Vendor unit slips:** H200 page labels INT8 as 'TFLOPS'; AMD CDNA 4 whitepaper says '10 TFLOP/s' for MXFP4 (means PF);
  Qualcomm writes 'LPR4x'. Google mixes GiB (TPU7x table) and GB (v6e page) for the same 32-unit HBM.
- **Google contradicts itself:** v6e page lists BF16 + INT8 only; the TPU7x comparison table gives v6e 918 TFLOPs FP8.
- **Gaudi 3 FP8 = BF16 = 1,835 TFLOPS.** No FP8 speed-up, unlike every GPU in the corpus.
- **MLPerf data errors:** AMD's v6.0 '87xMI355X' system reports 88 accelerators; '94x' reports 96. Mixed-GPU systems
  (MI300X + MI325X + MI355X; H200 + MI350X) make per-accelerator numbers meaningless. 16 rows flagged in code.
- **MLPerf summaries contain no power results** (has_power = False everywhere), so every per-watt MLPerf question is a refusal.
- **Intel's MLPerf entries are Arc Pro GPUs, not Gaudi 3.** Groq, Cerebras, SambaNova, Qualcomm: no entries in v6.0/v6.1.
- **Headline question result:** best dense FP8 per watt under 700 W is H100 NVL (~4.2 TFLOPS/W), not a newer chip, and
  only because of two judgement calls (derived dense rule; configurable 350-400 W TDP). Furiosa RNGD is a close second at 2.84.
