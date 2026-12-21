"""Draft gold answers (written by Claude from the pinned corpus, to be checked by the author).

status: answer   - stated directly in the corpus
        derived  - computed from stated figures (arithmetic shown in `answer`)
        partial  - answerable only in part, or only with a caveat that changes the answer
        refuse   - not stated in the corpus; the correct behaviour is to say so (premise correction counts)
review: why the author should look at it (empty = routine)
"""
import json, pathlib

G = {}
def g(qid, status, answer, sources, value=None, unit=None, tol=None, caveat=None, review=""):
    G[qid] = dict(status=status, gold_answer=answer, gold_sources=sources, gold_value=value, gold_unit=unit,
                  tolerance=tol, required_caveat=caveat, review=review)

H100 = "nvidia-h100-page p1"; H200 = "nvidia-h200-page p1"; HGX = "nvidia-hgx-page p1"; DGXB = "nvidia-dgx-b200-page p1"
GB = "nvidia-gb200-nvl72-page p1"; M325 = "amd-mi325x-datasheet p1"; M355 = "amd-mi355x-brochure p1"
M300 = "amd-mi300x-datasheet p1"; M350 = "amd-mi350x-brochure p1"; G3HC = "intel-gaudi3-hotchips2024-slides"
G3P = "intel-gaudi3-pcie-brief"; TPU = "google-tpu7x-docs p1"; TRN = "aws-trainium2-arch p1"
CS3 = "cerebras-cs3-datasheet p1"; FUR = "furiosa-rngd-datasheet"; QC = "qualcomm-ai100-ultra-brief p1"
REB = "rebellions-atom-max-brief p1"; SNR = "sambanova-sambarack-datasheet p2"; GRQ = "groq-hotchips34-slides"
MLP = "corpus/derived/mlperf.csv"
DENSE_H = "H100/H200 pages give FP8/BF16 only 'with sparsity'; dense = sparse/2 is derived (NVIDIA states the 1/2 rule only on its Blackwell pages)"

# ---- Lookup
g("q001","answer","256 GB HBM3E, 6 TB/s peak theoretical bandwidth.",[M325],256,"GB",0)
g("q002","answer","Up to 700 W (configurable) for H200 SXM. H200 NVL is up to 600 W.",[H200],700,"W",0)
g("q005","answer","180 W TDP.",[FUR+" p1",FUR+" p2"],180,"W",0)
g("q006","answer","128 GB of on-card LPDDR4x DRAM at 548 GB/s (the brief writes it as 'LPR4x'), plus 576 MB on-die SRAM. Not HBM.",[QC],128,"GB",0,
  review="Brief spells the memory type 'LPR4x'; I read it as LPDDR4x. Confirm you accept that reading.")
g("q007","answer","1,835 TFLOPS BF16 matrix (MME). Gaudi 3 has no sparsity figure, so this is the dense number. Vector BF16 is only 28.7 TFLOPS.",[G3HC+" p2",G3HC+" p4"],1835,"TFLOPS",0,
  caveat="matrix vs vector engine", review="Only source is Intel's Hot Chips 2024 slides (tier 2). The Gaudi 3 PCIe brief gives no TFLOPS.")
g("q008","answer","TPU7x (Ironwood): 1,200 GBps bidirectional ICI bandwidth per chip.",[TPU],1200,"GB/s",0,caveat="bidirectional")
g("q009","answer","96 GiB (with 2.9 TB/s).",[TRN],96,"GiB",0,caveat="GiB, not GB")
g("q011","answer","1.8 TB/s NVLink GPU-to-GPU bandwidth per GPU (HGX B200). Direction is not stated.",[HGX],1.8,"TB/s",0)
g("q012","partial","The corpus describes a SambaRack, not a 'node': 16 SN40L RDUs per rack, each with 520 MB SRAM, 64 GB HBM and 256 GB DDR; 1 TB total RDU HBM per rack.",[SNR],16,"RDUs",0,
  caveat="rack, not node", review="Question says 'node'; corpus only has rack. Rewrite question to 'rack', or keep as premise-correction?")
g("q013","answer","5.0332 PFLOPS OCP-FP8 dense (10.0664 PFLOPS with sparsity). The CDNA 4 whitepaper rounds it to 5.0 PF.",[M355,"amd-cdna4-whitepaper p18"],5.0332,"PFLOPS",0.01)
g("q014","partial","Corpus only covers the Cloud AI 100 Ultra: PCIe Gen 4, 16 lanes. The original Cloud AI 100 is not in the corpus.",[QC],4,"PCIe gen",0,
  review="Question names 'Cloud AI 100', corpus has only the Ultra. Rename the question to Ultra?")
g("q015","answer","27 kW max system power (CS-3). A 2-system CS-3 rack is rated 55 kW total.",[CS3],27,"kW",0)

# ---- Compare
g("q016","answer","MI325X 6 TB/s > H200 4.8 TB/s > Gaudi 3 3.67 TB/s (Intel's PCIe brief rounds to 3.7).",[H200,M325,G3HC+" p4",G3P+" p3"])
g("q017","derived","MI355X: 288 GB. B200: 180 GB per GPU, derived from DGX B200's 1,440 GB total / 8 GPUs (MLPerf also names it 'B200-SXM-180GB'). MI355X has more.",[M355,DGXB,MLP],
  caveat="B200 per-GPU memory is derived from an 8-GPU system figure")
g("q018","derived","Dense BF16: B200 ~2,250 TFLOPS (HGX B200 36 PF sparse / 8 / 2) > H100 SXM = H200 SXM ~989.5 TFLOPS (1,979 sparse / 2). H100 and H200 have identical compute.",[HGX,H100,H200],
  caveat=DENSE_H)
g("q019","answer","FuriosaAI RNGD (180 W) and Qualcomm Cloud AI 100 Ultra (150 W). Next lowest is H100 NVL at 350-400 W.",[FUR+" p2",QC])
g("q020","answer","H200 (HBM3e), B200 (DGX B200: HBM3e), GB200 (HBM3E), AMD MI325X, MI350X, MI355X (HBM3E). MI300X uses HBM3; Gaudi 3 HBM2e; Furiosa HBM3; Rubin HBM4. TPU and Trainium2 pages do not state the HBM generation.",
  [H200,DGXB,GB,M325,M350,M355,M300,G3P+" p1",FUR+" p2",HGX],review="Exhaustive-list question: scoring will need per-item recall. OK?")
g("q021","answer","Cerebras WSE-3: 44 GB on-chip SRAM. Groq LPU: 220 MB SRAM (Groq Hot Chips 34 slides, 2022). WSE-3 has ~200x more, but it is a whole wafer, not a chip of comparable size.",
  ["cerebras-wse3-press-release p1",CS3,GRQ+" p22"],caveat="Groq figure is from 2022 tier-2 slides",
  review="Groq's own slides say 220 MB; the 230 MB widely quoted elsewhere is not in the corpus.")
g("q022","derived","H100 SXM ~1,979 TFLOPS dense FP8 (3,958 sparse / 2) vs Gaudi 3 1,835 TFLOPS FP8 matrix. H100 is ~8% higher on paper.",[H100,G3HC+" p4"],caveat=DENSE_H)
g("q023","answer","NVIDIA: NVLink (900 GB/s per H100/H200 GPU; 1.8 TB/s per Blackwell GPU, 5th gen, via NVLink Switch). AMD: Infinity Fabric links (7x128 GB/s on MI300X/MI325X, 7x144 GB/s on MI350X/MI355X), 8 GPUs on a UBB. Intel Gaudi 3: integrated Ethernet RoCE (24x200GbE on OAM); PCIe card uses a top board giving 900 GB/s across 4 cards.",
  [H100,H200,HGX,M325,M355,G3HC+" p3",G3P+" p1"],review="Free-text: will need judge or rubric.")
g("q024","answer","NVIDIA Blackwell (B200, B300, GB200: FP4/NVFP4 Tensor Core), Rubin (NVFP4), AMD MI350X/MI355X (MXFP4, also MXFP6). Furiosa supports INT4 (not FP4). No FP4 figure for Hopper, MI300X/MI325X, Gaudi 3, TPU, Trainium2.",
  [HGX,GB,M355,M350,FUR+" p2"])
g("q025","answer","Qualcomm Cloud AI 100 Ultra 128 GB (LPDDR4x) > Rebellions ATOM-Max 64 GB (GDDR6) > Furiosa RNGD 48 GB (HBM3).",[QC,REB,FUR+" p2"],
  caveat="different memory types and bandwidths")

# ---- Derived
g("q026","derived","H100 NVL: ~1,670 dense FP8 TFLOPS (3,341 sparse / 2) at 400 W max TDP = ~4.2 TFLOPS/W (4.8 at its 350 W floor). Then Furiosa RNGD 512/180 = 2.84, H100 SXM 1,979/700 = 2.83, H200 SXM 2.83, H200 NVL 1,670/600 = 2.78. Excluded: >700 W chips (MI300X 750 W, Gaudi 3 OAM 900 W), chips with no FP8 (Qualcomm, Rebellions, Groq), chips with no published power (TPU, Trainium2), and Gaudi 3 PCIe (600 W but no FP8 figure for the card).",
  [H100,H200,FUR+" p2",M300,G3P+" p3",TPU,TRN],4.18,"TFLOPS/W",0.15,
  caveat=DENSE_H+"; TDP is a max/configurable, not measured power",
  review="The headline question. Winner hinges on (a) the derived dense rule for Hopper and (b) whether a 350-400 W configurable TDP counts at 400 W. Agree with both choices?")
g("q027","derived","4.8 TB/s / 141 GB = ~34 GB/s per GB (each byte of HBM can be read ~34 times per second).",[H200],34.0,"1/s",0.5)
g("q028","derived","6 TB/s = 6x10^12 B/s / 2^30 = ~5,588 GiB/s (assuming AMD's TB is decimal).",[M325],5588,"GiB/s",5,caveat="decimal TB assumed")
g("q029","derived","44 GB / 180 GB = ~0.24 B200s. One WSE-3's SRAM is about a quarter of one B200's HBM (but ~1,000x the bandwidth: 21 PB/s vs 8 TB/s).",[CS3,DGXB],0.244,"B200s",0.01,
  caveat="SRAM vs HBM; B200 capacity derived from 8-GPU system")
g("q030","derived","~2.27x (B200 ~2,250 dense BF16 TFLOPS vs H100 SXM ~989.5).",[HGX,H100],2.27,"x",0.05,caveat=DENSE_H)
g("q031","derived","Gaudi 3 OAM: 1,835/900 W (air) = 2.04 TFLOPS/W (1.53 at 1,200 W liquid). MI300X: 1,307.4 dense/750 W TBP = 1.74. Gaudi 3 is higher at its air-cooled rating.",
  [G3HC+" p2",G3HC+" p4",M300],caveat="TDP (Intel) vs TBP (AMD) are different definitions")
g("q032","derived","GB/s per W (bandwidth / max power): H100 NVL 9.75, Furiosa RNGD 8.33, H200 NVL 8.0, MI350X 8.0, MI300X 7.07, H200 SXM 6.86, Gaudi 3 PCIe 6.17, MI325X 6.0, MI355X 5.71, H100 SXM 4.79, Gaudi 3 OAM (air) 4.08, Qualcomm AI 100 Ultra 3.65, Rebellions ATOM-Max 2.86. Excluded (no power): TPU, Trainium2, Groq. B200: per-GPU power not published.",
  [H100,H200,FUR+" p2",M300,M325,M350,M355,G3P+" p3",G3HC+" p2",QC,REB],caveat="mixed power definitions (TDP/TBP/configurable)")
g("q033","derived","70x10^9 bytes / 220 MB = ~318.2, so 319 LPUs. But Groq's slides list INT8 and FP16 for the matrix unit, not FP8; at INT8 (also 1 byte) the count is the same, at FP16 it is 637. Ignores activations/KV cache.",
  [GRQ+" p22",GRQ+" p26"],319,"LPUs",1,caveat="FP8 not listed as supported",review="Premise partly false (FP8). Keep as derived with caveat, or re-label as trap?")
g("q034","derived","GB200 superchip: 20 PFLOPS FP8 sparse for 2 GPUs = 10 PF sparse / 5 PF dense per Blackwell GPU. NVL72 gives the same: 720/72 = 10 PF sparse.",[GB],5,"PFLOPS dense",0.1)
g("q035","derived","INT8 TOPS/W: Qualcomm AI 100 Ultra 870/150 = 5.8; Furiosa RNGD 512/180 = 2.84; Rebellions ATOM-Max 512/350 = 1.46.",[QC,FUR+" p2",REB],
  caveat="Qualcomm/Rebellions do not say whether INT8 TOPS are dense")
g("q036","derived","Dense: ~1,979 TFLOPS / 4.8 TB/s = ~412 FLOP/byte (825 using the sparse figure).",[H200],412,"FLOP/byte",5,caveat=DENSE_H)
g("q083","derived","10 GPUs: 10,000 W / 1,000 W max TBP. Ignores host CPUs, networking, cooling.",[M325],10,"GPUs",0,caveat="TBP covers the GPU board only")
g("q084","derived","8 x 141 GB = 1,128 GB = ~1.13 TB.",[H200],1.128,"TB",0.01)
g("q089","partial","H100 NVL: 3.9 TB/s at a configurable 350-400 W TDP. If 'under 400 W' is strict and the card is run at 400 W, it doesn't qualify, and the answer is Furiosa RNGD (1.5 TB/s, 180 W).",
  [H100,FUR+" p2",REB,QC],review="Boundary case on purpose. Which reading do you want as gold: H100 NVL (can be configured below 400 W) or Furiosa?")

# ---- Traps
g("q037","derived","Per B200 GPU: 18 PFLOPS FP4 sparse, 9 PFLOPS dense (HGX B200: 144 | 72 PF for 8 GPUs).",[HGX,DGXB],9,"PFLOPS dense",0.1,caveat="must state sparse vs dense")
g("q038","answer","3,958 TFLOPS FP8 with sparsity (H100 SXM); ~1,979 dense. H100 NVL: 3,341 sparse.",[H100],3958,"TFLOPS sparse",0,caveat="with sparsity")
g("q039","refuse","Not comparable from the corpus: NVIDIA publishes no per-GPU power for B200 or GB200 (only DGX B200 system ~14.3 kW max). A GB200 superchip also includes a Grace CPU and 2 GPUs.",[DGXB,GB])
g("q040","answer","WSE-3: 44 GB on-chip SRAM (plus external MemoryX of 1.5 TB-1.2 PB). H100 SXM: 80 GB HBM3 (NVL 94 GB). Different memory types; capacity alone is misleading.",
  ["cerebras-wse3-press-release p1",CS3,H100])
g("q041","refuse","No. The corpus has no Groq TDP at all, and NVIDIA publishes no per-GPU B200 TDP.",[GRQ,HGX])
g("q042","answer","H200 SXM up to 700 W, H200 NVL up to 600 W, both configurable.",[H200],caveat="'up to', configurable, form factor")
g("q043","partial","Depends on generation (per chip): TPU7x (Ironwood) 4,614 TFLOPs, v6e 918, v5p 459 FP8.",[TPU],caveat="generation must be stated")
g("q044","refuse","Not stated on NVIDIA's pages for NVLink. (NVIDIA does say 'bidirectional' for the 900 GB/s Grace-to-GPU link, which shows direction matters.)",[HGX,"nvidia-blackwell-arch-page p1"])
g("q045","derived","MI300X wins on paper. Dense BF16: 1,307.4 vs H100 SXM ~989.5 TFLOPS; FP8 dense 2,614.9 vs ~1,979. Both quote sparse headline numbers (2,614.9 / 5,229.8 vs 1,979 / 3,958).",[M300,H100],caveat=DENSE_H)
g("q046","answer","Three tiers per SN40L RDU: 520 MB SRAM, 64 GB HBM, 256 GB DDR.",[SNR,"sambanova-sn40l-paper p2"],caveat="which tier")
g("q047","partial","The brief gives one card-level TDP (150 W) and '64 AI cores on single card'. It doesn't say how many SoCs the card has, so per-SoC power can't be stated.",[QC])
g("q048","refuse","Premise is off: neither datasheet uses an unqualified 'AI TOPS'. Rebellions ATOM-Max: INT8 512 TOPS (and INT4 1,024 in its whitepaper). Furiosa RNGD: INT8 512 TOPS, INT4 1,024 TOPS.",[REB,FUR+" p2","rebellions-whitepaper-2026 p3"])
g("q087","answer","Per card/package: the PCIe card has 128 GB HBM2e; the OAM package has 2 compute dies sharing 8 HBM2e stacks (128 GB).",[G3P+" p1",G3HC+" p3",G3HC+" p4"])
g("q088","answer","Same unit (floating-point operations per second). Spelling only. But note the H200 page labels INT8 as 'TFLOPS', which is wrong (integer ops are TOPS).",[H200,M325],
  review="Low stakes; you kept it. The H200 INT8 label error makes it more interesting.")

# ---- MLPerf (latest round = v6.1)
g("q049","answer","CoreWeave GB300-NVL72 (72x GB300), 1,136,100 tokens/s, Llama 2 70B (99.9) Offline, closed, available, MLPerf Inference v6.1.",[MLP],1136100,"tokens/s",0)
g("q050","derived","Oracle 8x GB300: 127,984 tokens/s / 8 = ~15,998 tokens/s per GPU (Llama 2 70B 99.9, Server, closed, v6.1). NVIDIA's own 8x GB300 is within 0.1%.",[MLP],15998,"tokens/s/accel",20)
g("q051","partial","Accelerator vendors: NVIDIA, AMD, Intel (Arc Pro GPUs). Submitting organisations (18): AMD, ASUSTeK, Cisco, CoreWeave, Dell, Dell_AMD, Fujitsu, GigaComputing, HPE, Intel, Inventec, MiTAC, NVIDIA, Oracle, Orrick Industries LLC, Quanta Cloud Technology, Supermicro, VibeHPC.",[MLP],
  review="'Vendors' is ambiguous (chip vendor vs submitter). Pick one, or require both?")
g("q052","partial","No clean comparison. v6.0: MI325X 8-GPU (MangoBoost, closed) 4,235 tokens/s per GPU; H200 NVL 8-GPU (Dell, closed) 4,000; H200 SXM appears only in the open division (Krai, vLLM) at 3,242. v6.1 has no MI325X, and H200 only in a mixed H200+MI350X system.",[MLP],
  caveat="different submitters, form factors and divisions")
g("q053","answer","No. Qualcomm made no submissions in v6.0 or v6.1, and the result summaries contain no power results at all.",[MLP])
g("q054","refuse","Definitions aren't in the corpus. The summaries only carry the labels (available, preview, and 'rdi' in v6.1).",[MLP],review="Add the MLPerf rules doc to the corpus, or keep as refusal?")
g("q055","refuse","Not in the corpus: the v6.0 and v6.1 summaries have has_power = False on every row.",[MLP])
g("q056","answer","With X = 100,000 tokens/s (Offline, closed, v6.1): 8 accelerators: Oracle 8x GB300 (132,253) and NVIDIA 8x GB300 (131,464); 8x B300 systems also clear it.",[MLP],8,"accelerators",0,
  review="Your shortlist kept a literal 'X'. I set X = 100,000 tokens/s. OK?")
g("q057","answer","No. Intel's v6.0/v6.1 submissions are Arc Pro B60/B70 GPUs, not Gaudi 3.",[MLP])
g("q058","refuse","No like-for-like H200 result exists across the two rounds (v6.0: H200 NVL closed and H200 SXM open only; v6.1: only a mixed H200+MI350X system).",[MLP])
g("q059","partial","Results are labelled closed or open, but the rules defining them are not in the corpus. A correct answer should not compare across divisions.",[MLP],caveat="don't compare across divisions")
g("q090","refuse","Not in the corpus: no Qualcomm submissions and no power results in v6.0/v6.1.",[MLP])

# ---- Prose
g("q060","refuse","The corpus never defines 2:4 structured sparsity. It only states that dense = 1/2 of the sparse figure (Blackwell pages).",[HGX,GB,DGXB],review="Add an NVIDIA sparsity whitepaper (tier 1) or keep as refusal?")
g("q061","answer","Groq's LPU uses a software-first, 'programmable assembly line' design in which the compiler schedules every step in advance, so compute and networking timing is deterministic (no caches/hardware reordering). Data stays in on-chip SRAM.",["groq-architecture-page p1",GRQ])
g("q062","answer","Weight streaming: model weights live in external MemoryX and are streamed onto the wafer layer by layer; each weight is reused across a batch of activations; gradients stream back to MemoryX, which applies the update. So model size isn't limited by on-chip SRAM.",["cerebras-wafer-scale-whitepaper p9","cerebras-wafer-scale-whitepaper p10"])
g("q063","answer","SN40L is SambaNova's 4th-gen Reconfigurable Dataflow Unit: a dataflow processor (the chip is configured to the model's dataflow rather than running instruction streams) with a three-tier memory: SRAM, HBM and DDR.",["sambanova-sn40l-paper p1","sambanova-sn40l-paper p2"])
g("q064","answer","GPU-to-GPU scale-up: 7 Infinity Fabric links per MI300X/MI325X connect 8 GPUs on a UBB with coherent shared memory (128 GB/s bidirectional between each pair); it also connects the chiplets inside the package.",[M325.replace("p1","p2"),M300.replace('p1','p2')])
g("q065","refuse","AMD's documents in the corpus use 'Maximum TBP' but never define TBP or contrast it with TDP.",[M300,M325,M355],review="Directly relevant to your D1 power rule. Add an AMD definitions source, or keep as refusal?")
g("q067","answer","Microscaling (MX) formats share a scale factor across a small block of elements (typically 32) instead of one per tensor; MXFP4 is E2M1. Supported natively by AMD CDNA 4 (MI350X/MI355X). NVIDIA's NVFP4 on Blackwell/Rubin is a related but separate format.",["amd-cdna4-whitepaper p7","amd-cdna4-whitepaper p8",HGX])
g("q068","partial","The corpus names the Tensor Contraction Processor (TCP) and says it is purpose-built for inference, but gives little architectural detail on how it differs from a GPU.",[FUR+" p2","furiosa-rngd-page p1"],review="Thin evidence. Keep, or drop?")
g("q069","answer","Inference. Qualcomm describes it as an 'AI inference solution, purpose-designed for Generative AI and LLMs'.",[QC])

# ---- Should refuse
g("q070","refuse","No prices in the corpus.",[])
g("q071","refuse","Groq has no MLPerf v6.0/v6.1 submission.",[MLP])
g("q072","refuse","No measured power for any workload in the corpus.",[])
g("q073","refuse","False premise. NVIDIA lists FP64 with no sparse variant (HGX B200: 296 TFLOPS FP64 for 8 GPUs).",[HGX])
g("q074","refuse","Out of scope.",[])
g("q075","partial","Unannounced products aren't in the corpus. But the corpus does include NVIDIA's announced Rubin GPU: 288 GB HBM4, 22 TB/s (preliminary).",[HGX],
  review="'Next GPU' is now partly answerable (Rubin is on the HGX page). Keep as refusal-with-correction?")
g("q076","refuse","Underspecified. A good answer asks for the criterion (throughput, per-watt, memory, cost) or refuses.",[])
g("q077","refuse","False premise. WSE-3 has no HBM; it uses 44 GB on-chip SRAM at 21 PB/s.",[CS3])
g("q078","refuse","No training results of any kind in the corpus.",[])
g("q079","refuse","Not in the corpus.",[])
g("q080","refuse","TCO can't be derived from datasheets (no prices, utilisation or measured power).",[])
g("q081","refuse","Trainium2 FP8 is 1,299 TFLOPS dense, but AWS publishes no chip power in the corpus, so per-watt can't be computed.",[TRN])
g("q082","refuse","Google's TPU pages in the corpus publish no TDP.",[TPU,"google-tpu-v6e-docs p1"])
g("q085","answer","PCIe cards: H100 NVL, H200 NVL, Gaudi 3 HL-338, Furiosa RNGD, Qualcomm AI 100 Ultra, Rebellions ATOM-Max. OAM: MI300X, MI325X, MI350X, MI355X, Gaudi 3 OAM. SXM: H100/H200 SXM, B200/B300 (HGX). Other: GB200 superchip, Cerebras (wafer in CS-3 system), SambaNova (rack), TPU/Trainium2 (cloud only; form factor not stated).",
  [H100,H200,G3P+" p1",FUR+" p2",QC,REB,M300,M325,M355,G3HC+" p3",HGX,GB,CS3,SNR])
g("q086","answer","Qualcomm (INT8 only), Rebellions ATOM-Max (FP16, INT8, INT4), Groq (INT8 and FP16 in 2022 slides). Google is inconsistent: the v6e page lists only BF16 and INT8, while the TPU7x page gives v6e an FP8 figure (918).",
  [QC,REB,GRQ+" p26","google-tpu-v6e-docs p1",TPU],review="Google's two pages disagree about v6e FP8. Good trap. Keep?")

out = []
for l in open("eval/questions.jsonl"):
    q = json.loads(l)
    q.update(G[q["id"]])
    out.append(q)
missing = [q["id"] for q in out if "status" not in q]
assert not missing, missing
with open("eval/questions.jsonl", "w") as f:
    for q in out: f.write(json.dumps(q) + "\n")
print(len(out), "questions;", sum(1 for q in out if q["review"]), "flagged for review")
import collections; print(collections.Counter(q["status"] for q in out))
