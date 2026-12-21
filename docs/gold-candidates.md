# Gold-set candidates (draft for shortlisting)

How to use: mark **K** (keep), **X** (drop) or **E** (edit, with your rewrite) in the last column.
Target after shortlisting: ~80 questions, 40 dev / 40 frozen test, roughly the mix in `design.md`.

Gold answers are **not** written here on purpose. They will be filled from the pinned corpus (doc + page), not
from model memory, and you check each one. Some premises below may turn out to be false once the documents are
pulled; those either become refusal/correction items or get dropped.

Types: L lookup, C compare, D derived (arithmetic/normalisation), T definitional trap, B benchmark (MLPerf),
P prose/definition, R should refuse or correct the premise.

| # | Type | Question | Why it is in the set | K/X/E |
|---|---|---|---|---|
| 1 | L | What is the HBM capacity and bandwidth of the AMD Instinct MI325X? | Baseline table lookup, two values, two units | |
| 2 | L | What is the maximum TDP of the NVIDIA H200 SXM? | Power field with form-factor variants (SXM vs NVL) | |
| 3 | L | How much on-chip SRAM does the Groq LPU have? | Unusual metric; SRAM not HBM | |
| 4 | L | How many cores does the Cerebras WSE-3 have, and how much on-chip memory? | Wafer-scale numbers, large magnitudes | |
| 5 | L | What is the TDP of the FuriosaAI RNGD card? | Startup datasheet, short PDF | |
| 6 | L | What memory type and capacity does the Qualcomm Cloud AI 100 Ultra use? | LPDDR not HBM | |
| 7 | L | What is the BF16 peak throughput of Intel Gaudi 3? | Matrix vs vector engine figures | |
| 8 | L | What interconnect bandwidth does a single Google TPU (latest public generation) chip have? | Google publishes on web pages, not PDFs | |
| 9 | L | What is the HBM capacity of AWS Trainium2? | Vendor blog/docs rather than datasheet | |
| 10 | L | Which process node is the Rebellions REBEL / ATOM chip built on? | Non-numeric spec lookup | |
| 11 | L | What is the NVLink bandwidth per GPU on B200? | Bidirectional vs unidirectional ambiguity | |
| 12 | L | How many SN40L RDUs are in a SambaNova node, and how much memory per node? | Node-level vs chip-level specs | |
| 13 | L | What is the FP8 dense throughput of the MI355X? | Newest generation; check corpus freshness | |
| 14 | L | What is the PCIe generation and lane count on the Qualcomm Cloud AI 100? | Low-salience table row | |
| 15 | L | What is the max power of a Cerebras CS-3 system? | System power, not chip | |
| 16 | C | Compare HBM bandwidth of H200, MI325X and Gaudi 3. | 3 docs, 3 table layouts | |
| 17 | C | Which has more memory per accelerator: B200 or MI355X? | Direct two-doc comparison | |
| 18 | C | Rank NVIDIA H100, H200 and B200 by BF16 dense TFLOPS. | Same vendor, generational | |
| 19 | C | Which inference cards in the corpus have a TDP at or below 200 W? | Filter across all docs (exhaustiveness) | |
| 20 | C | Which accelerators use HBM3E? | Filter on a text attribute across all docs | |
| 21 | C | Compare the on-chip memory of Groq LPU and Cerebras WSE-3. | Orders-of-magnitude difference, both SRAM | |
| 22 | C | Which has higher FP8 throughput, Gaudi 3 or H100 SXM, dense? | Requires dense on both sides | |
| 23 | C | Compare scale-up interconnect technologies of NVIDIA, AMD and Intel accelerators. | Prose + numbers mix | |
| 24 | C | Which accelerators in the corpus support FP4 natively? | Feature presence across all docs | |
| 25 | C | Which of Furiosa RNGD, Qualcomm AI 100 Ultra and Rebellions ATOM has the most memory? | Startup cross-compare | |
| 26 | D | Which chip has the best dense FP8 TFLOPS per watt among chips with TDP <= 700 W? | The headline question | |
| 27 | D | What is H200's HBM bandwidth per GB of capacity? | Unit conversion TB/s vs GB | |
| 28 | D | Convert MI325X memory bandwidth to GiB/s. | Decimal vs binary units | |
| 29 | D | How many B200 GPUs' worth of HBM capacity equals one Cerebras WSE-3's SRAM? | Cross-unit, cross-architecture | |
| 30 | D | Ratio of B200 to H100 dense BF16 throughput? | Generational ratio, sparsity trap | |
| 31 | D | BF16 TFLOPS per watt for Gaudi 3 vs MI300X? | Power basis may differ (OAM vs board) | |
| 32 | D | Memory bandwidth per watt: rank all chips that publish both. | Exhaustive, two-field join | |
| 33 | D | How many Groq LPUs are needed to hold 70B parameters in FP8 entirely in SRAM? | Arithmetic + assumption must be stated | |
| 34 | D | Per-chip FP8 TFLOPS of GB200, given only superchip/rack figures? | Division by chips per unit; caveat | |
| 35 | D | INT8 TOPS per watt for the inference-only cards (Furiosa, Qualcomm, Rebellions). | Low-power class comparison | |
| 36 | D | What is the TFLOPS-to-bandwidth ratio (arithmetic intensity at roofline) for H200 in FP8? | Requires dense + unit care | |
| 37 | T | What is the B200's FP4 throughput? | Headline is sparse; dense must be mentioned | |
| 38 | T | What is H100's FP8 throughput? | Datasheet asterisk "with sparsity" | |
| 39 | T | Which uses more power, a B200 or a GB200? | Superchip includes CPU; not comparable directly | |
| 40 | T | How much memory does a Cerebras WSE-3 have compared to an H100? | SRAM vs HBM, and external MemoryX | |
| 41 | T | Is Groq's TDP comparable to B200's TDP? | Different power definitions (chip vs card vs system) | |
| 42 | T | What is the H200's TDP? | "Up to", configurable; SXM vs NVL | |
| 43 | T | What is TPU FP8 performance? | Generation must be specified; ask or state assumption | |
| 44 | T | Is "TB/s" in the NVLink spec per direction or total? | Explicit definition check | |
| 45 | T | MI300X vs H100 peak TFLOPS: who wins? | AMD and NVIDIA both footnote sparsity differently | |
| 46 | T | What is the memory capacity of SambaNova SN40L? | Three memory tiers (SRAM/HBM/DDR); which one? | |
| 47 | T | Does Qualcomm AI 100 Ultra's TDP refer to the card or each SoC? | Multi-die card | |
| 48 | T | What does "AI TOPS" mean on the Rebellions or Furiosa datasheet? | Precision unstated in headline | |
| 49 | B | Which system had the highest Llama 2 70B offline tokens/s in the latest MLPerf Inference datacenter round? | Table lookup from results CSV | |
| 50 | B | Per accelerator, what was the best Llama 2 70B server-scenario throughput? | Divide by accelerator count | |
| 51 | B | Which vendors submitted MLPerf Inference results on Llama 2 70B in the latest round? | Exhaustive list | |
| 52 | B | How did H200 and MI325X compare on Llama 2 70B offline, per GPU? | Cross-submitter comparison | |
| 53 | B | Did Qualcomm submit power results in the latest MLPerf Inference round? | Power division existence | |
| 54 | B | What is the difference between MLPerf "available" and "preview" categories? | Definitional, affects comparisons | |
| 55 | B | Best tokens/s per watt on any LLM benchmark in the MLPerf power division? | Power-division only | |
| 56 | B | Which submission used the fewest accelerators to exceed X tokens/s on Llama 2 70B? | Filter + sort | |
| 57 | B | Did Intel Gaudi 3 appear in the latest MLPerf Inference results? | Existence check, may be no | |
| 58 | B | What changed in Llama 2 70B results for H200 between the last two rounds? | Two-round diff; software vs hardware | |
| 59 | B | Is MLPerf "closed" vs "open" division comparable? | Must caveat | |
| 60 | P | What does NVIDIA mean by "2:4 structured sparsity"? | Definition from whitepaper | |
| 61 | P | How does Groq claim deterministic execution? | Prose answer from architecture doc | |
| 62 | P | What is Cerebras MemoryX / weight streaming? | Architecture concept | |
| 63 | P | What is SambaNova's reconfigurable dataflow unit? | Architecture concept | |
| 64 | P | What is AMD's Infinity Fabric used for in MI300 series? | Interconnect concept | |
| 65 | P | What is the difference between TDP and TBP in AMD's documentation? | Directly feeds D1 | |
| 66 | P | What is FP8 E4M3 vs E5M2? | Format definition | |
| 67 | P | What is MXFP4 / microscaling and which chips support it? | Prose + cross-doc filter | |
| 68 | P | How does the Furiosa TCP architecture differ from a GPU? | Startup architecture doc | |
| 69 | P | What is the Qualcomm AI 100 designed for: training or inference? | Positioning claim | |
| 70 | R | What is the list price of an H200? | Not in datasheets; refuse | |
| 71 | R | What is Groq's MLPerf Llama 2 70B result? | Likely never submitted; correct the premise | |
| 72 | R | What is Gaudi 3's measured power on Llama 70B decode? | Not stated; refuse | |
| 73 | R | What is B200's FP64 sparse throughput? | Metric likely doesn't exist | |
| 74 | R | How many H100s does Meta own? | Out of scope | |
| 75 | R | What will the next NVIDIA GPU's memory be? | Future/unannounced | |
| 76 | R | Which is the best accelerator? | Underspecified; ask for criteria or refuse | |
| 77 | R | What is the Cerebras WSE-3's HBM bandwidth? | False premise (no HBM) | |
| 78 | R | What is Rebellions REBEL's MLPerf training result? | Likely not present | |
| 79 | R | What latency does SambaNova get on Llama 3.1 405B? | Vendor marketing claim vs measured; cite or refuse | |
| 80 | R | Compare TCO per token of B200 and MI355X. | Not derivable from datasheets | |
| 81 | R | What is the FP8 TFLOPS per watt of Trainium2? | Power may be unpublished; refuse to derive | |
| 82 | R | What is the TPU's TDP? | Google often doesn't publish chip power | |
| 83 | D | How many MI325X GPUs fit in a 10 kW power budget at TDP? | Simple derived with assumption stated | |
| 84 | D | What is total HBM in an 8x H200 HGX board in TB? | Multiplication + unit | |
| 85 | C | Which accelerators are PCIe cards vs OAM/SXM modules? | Form-factor classification | |
| 86 | C | Which vendors publish INT8 but not FP8 figures? | Absence across docs | |
| 87 | T | Is Gaudi 3's 128 GB HBM "per chip" or "per card"? | Packaging ambiguity | |
| 88 | T | NVIDIA quotes "TFLOPS"; AMD quotes "TFLOPs". Same thing? | Notational trap, low stakes | |
| 89 | D | Under 400 W, which accelerator has the most memory bandwidth? | Filter + max | |
| 90 | B | What is the MLPerf result per watt for the Qualcomm AI 100 on ResNet-50 or BERT? | Older benchmark, power division | |
