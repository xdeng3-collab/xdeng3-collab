# Phase 1: Literature review

**Project:** Age-of-information-aware communication for lifelong MAPF under bursty network failures
**Status:** first pass, 2026-12-07. This is a targeted review, not yet a PRISMA-style systematic one (§7 says what is missing).
**How to read the evidence tags:**
- **[read]** I or a fetch agent read the paper's text.
- **[abstract]** Only the abstract or a search snippet was seen.
- **[known]** A well-established work cited from background knowledge, not re-read for this review.

Before citing any number below in a paper, check it against the PDF.

---

## 1. Short answer

The *general* idea is **not new**. Several parts of it are already taken:
- Selective, "only when it changes someone's decision" communication for MAPF: DCC (2021), the 2025–26 Padua thesis, and IC-MAPF.
- AoI coupled with priority-based MAPF decisions: Bor-Yaliniz et al., arXiv 2612.01788, posted **six days ago** (1 Dec 2026).
- Wireless, bandwidth-limited *lifelong* MAPF with risk-weighted uplink scheduling: Cao et al., arXiv 2601.08214, Jan 2026.
- Risk-weighted AoI for collision avoidance: an established line of work in V2X.

What I could **not** find, and what is still a plausible gap, is the *intersection* of four things:
1. **Lifelong** MAPF with a throughput objective.
2. **Bursty / Gilbert–Elliott** link losses, rather than i.i.d. losses.
3. An explicit **per-tick transmission budget**.
4. A **scheduling rule that decides who transmits**, driven by the *planning consequence* of stale beliefs (conflict risk × staleness) rather than by raw AoI.

Every close neighbour misses at least two of these four (see the gap matrix in §5). One more thing is missing: nobody has studied *planner-belief consistency*, meaning which robots must share a fresh picture for a deterministic decentralized planner such as PIBT to stay consistent. That angle came out of the pilot (see `02_novelty_feasibility.md`). It may be the sharper contribution.

## 2. Closest prior work (the papers a reviewer will raise)

| # | Work | Setting | Network model | Who transmits / when | Gap vs. this project |
|---|------|---------|---------------|----------------------|----------------------|
| C1 | **Cao, Liu, Li, Vucetic.** *Hybrid Centralized–Distributed Control for Lifelong MAPF over Wireless Connections.* arXiv [2601.08214](https://arxiv.org/abs/2601.08214), Jan 2026. **[read, partly]** | Lifelong MAPF, grid, stochastic execution. Maps: empty, random, maze, den312d. N ≤ 256 (per the fetch summary). | Single AP. Resource blocks plus finite-blocklength loss. **Per-step success draws are independent; no burst model.** | Uplink senders are chosen by greedy submodular *risk-center coverage* under a budget K. The cloud sends residual corrections over the downlink. | The closest work. It already does lifelong + bandwidth budget + risk-aware sender selection. It does *not* model bursty loss, AoI or belief staleness, is learned (BC + actor-critic), and has no released code. **Any contribution must be clearly differentiated from C1.** |
| C2 | **Bor-Yaliniz, Dogru, Kaddoum.** *Joint SAGIN Resource Allocation and MAPF for Digital-Twin-Supported Remote Robotic Applications.* arXiv [2612.01788](https://arxiv.org/abs/2612.01788), 1 Dec 2026. **[read]** | Priority-based MAPF (their earlier PANAMA planner), finite missions, N = 16–32. | Satellite/air/ground links with deterministic delay expressions. **No packet loss, no bursts.** | Not scheduled. They optimize CPU allocation (the PARA MINLP). AoI is *measured* via an AoI-weighted priority-inconsistency metric. | Already couples AoI to "did stale information change a priority/conflict decision". Their future work explicitly lists "priority- and AoI-aware scheduling", **so this group may publish that next.** No throughput, not lifelong. |
| C3 | **Ma, Luo, Pan.** *Learning Selective Communication for MAPF* (DCC). RA-L 7(2), 2022 ([arXiv 2109.05413](https://arxiv.org/abs/2109.05413)). **[abstract]** | One-shot MAPF, learned (MARL). | Ideal. | Communicate with a neighbour only if its presence changes your decision. | It is the "decision-relevance" criterion. No network imperfection, no budget, not lifelong, and it scales poorly beyond ~64 agents (per SCRIMP). |
| C4 | **Shaaban Aly (supervisor A. Zanella).** *A Goal-Oriented Communication Approach for Autonomous Mobile Robots.* MSc thesis, U. Padova, 2025–26 ([PDF](https://thesis.unipd.it/bitstream/20.500.12608/112989/1/Aly_MahmoudMohamedShaabanMohamedShaaban.pdf)). **[read]** | SCRIMP plus a learned transmit gate. One-shot. N = 8–128. | Ideal channel (no loss). | A learned gate decides *whether* to send. They report a >97% message reduction at a preserved success rate. | Shows that most MAPF messages are irrelevant. Its future work lists "event-triggered execution", "bandwidth as an explicit constraint" and "to whom to transmit". **Zanella's group is an AoI/goal-oriented-comm group and is a likely competitor.** |
| C5 | **Muppasani et al.** *Towards Information-Optimized MAPF* (IC-MAPF). arXiv [2510.09469](https://arxiv.org/abs/2510.09469), v2 Feb 2026. **[read]** | One-shot, stay-at-target. Moving AI maps. TurtleBot4 hardware demo. | Not modelled. | Conflict-triggered, tiered information escalation. They report 2×–23× fewer "information units" than SCRIMP, DCC and EPH. | Event-triggered, conflict-driven sharing for MAPF is already there. No loss or delay, not lifelong. |
| C6 | **Vyaltsev, …, Skrynnik.** *Learning to Communicate Locally for Large-Scale MAPF* (LC-MAPF). arXiv [2605.07637](https://arxiv.org/abs/2605.07637), May 2026. **[read]** | POGEMA, one-shot, up to 5k agents. | Robustness test that replaces messages with noise at 20% / 50%, independently. | All neighbours within radius 5 (≤ 12 neighbours), 4 rounds. | The POGEMA group itself treats message failure only as i.i.d. noise. Bursty loss is unaddressed even in the benchmark's home lab. |
| C7 | **Sun, Xu, Malikopoulos.** *Hierarchical MARL for Warehouse Robot Coordination under Communication Loss.* arXiv [2609.33637](https://arxiv.org/abs/2609.33637), Sep 2026. **[read, partly]** | Grid warehouse, episodic goal reaching, N = 20–100. | Per-message Bernoulli loss p ∈ {0.2, 0.4, 0.6} (per the fetch summary). **No bursts.** | Fixed groups. A GRU predicts missing messages. | "Predict the missing state" is a baseline family we must compare against (or explain why we don't). Not lifelong, no scheduling. |
| C8 | **Choudhury et al.** *Trackability-aware AoI for V2V safety.* arXiv [2012.04774](https://arxiv.org/abs/2012.04774). **[abstract]** Also *Safety-tiered ISAC scheduling with history-aware VoI*, arXiv [2611.30420](https://arxiv.org/abs/2611.30420). **[abstract]** | Vehicular safety beacons (802.11p / C-V2X). | Realistic MAC. | Rates are weighted by tracking error or collision risk instead of plain AoI. | "Risk-weighted AoI beats plain AoI for collision safety" is **established in V2X**. Transplanting it to MAPF is not novel by itself. The new part would have to be the *planning* consequence: throughput and deadlock under a lifelong discrete planner. |
| C9 | **LoIU (Loss of Information Utility) for robot teams.** arXiv [2506.14237](https://arxiv.org/abs/2506.14237). **[abstract]** | Robot-team status updates. | — | A freshness × utility metric. They report a ~33–44% task-reliability gain over AoI, AoII, UoI and AoCI. | A competing "value of information" metric family to cite and possibly compare against. |

## 3. Background, by area

### 3.1 MAPF, lifelong MAPF and decentralized planners
- **PIBT** (Okumura et al., IJCAI 2019 / AIJ 2022) **[known]**. One-step priority inheritance with backtracking. It is the standard fast lifelong planner, and decentralizable in principle because priorities are local. Python reference implementation: [Kei18/pypibt](https://github.com/Kei18/pypibt) (MIT, per its README).
- **LaCAM / LaCAM\*** (Okumura, AAAI 2023 / IJCAI 2023) **[known]**. Centralized, uses PIBT as its successor generator. Code: [Kei18/lacam3](https://github.com/Kei18/lacam3) (MIT, per its README).
- **RHCR** (Li et al., AAAI 2021, lifelong MAPF in large warehouses) **[known]**. Code is under the *USC Research License*, which allows non-commercial use only. Usable for research, but read the terms before redistributing.
- **Learn to Follow / FOLLOWER** (Skrynnik et al., AAAI 2024) **[read: abstract + repo]**. Decentralized lifelong MAPF on POGEMA. Code: [Cognitive-AI-Systems/learn-to-follow](https://github.com/Cognitive-AI-Systems/learn-to-follow), MIT.
- **MAPF-GPT** (Andreychuk et al., AAAI 2025) **[abstract]**. Imitation-learned, decentralized, evaluated on lifelong MAPF. Code: [Cognitive-AI-Systems/MAPF-GPT](https://github.com/Cognitive-AI-Systems/MAPF-GPT), MIT.
- **GD-RHCR** (arXiv [2608.17928](https://arxiv.org/abs/2608.17928), Aug 2026) **[abstract]**. Partitions agents by a transitive communication relation and plans each group in parallel, using PIBT as the fallback. This is relevant if communication range defines the groups.
- **Concurrent planning and execution in lifelong MAPF** (AAAI 2025, [ojs 34506](https://ojs.aaai.org/index.php/AAAI/article/view/34506/36661)) **[abstract]**. Treats communication delay as one source of execution delay.

### 3.2 Communication-aware and learned-communication MAPF
- **DHC** (Ma, Luo, Ma, ICRA 2021), **DCC** (RA-L 2022), **PICO** (Li et al., 2022, prioritized communication), **MAGAT** (Li et al., 2021), **SCRIMP** (Wang et al., IROS 2023; code [marmotlab/SCRIMP](https://github.com/marmotlab/SCRIMP), MIT), **MAGAT+ / HMAGAT** (Jain et al., 2025–26), **LC-MAPF** (2026), **PC2P** (arXiv 2601.03301). **[abstract / known]** Common pattern: messages are exchanged every step over an ideal channel. Robustness, where tested at all, uses i.i.d. drop or noise (LC-MAPF).
- **Execution-time robustness without learning:**
  - k-robust MAPF and robust execution policies (Atzmon et al., JAIR 2020) **[abstract]**.
  - MAPF-DP and Minimal Communication Policies (Ma, Kumar, Koenig, AAAI 2017) **[abstract]**.
  - Action Dependency Graph (Hönig et al., RA-L 2019) **[abstract]**: robots communicate only on action completion.
  - Switchable ADG (Berndt et al.) **[abstract]**.
  - WSCaS (Wang & Rubenstein, RA-L 2020) **[abstract]**: decentralized MAPF with modelled packet loss; makespan grows roughly with the loss rate.
- **Provably safe coordination under unreliable communication** (Mannucci, Pallottino, Pecora, RA-L 2019) **[abstract]**. Safety holds under pure delay. With packet loss, the probability of unsafety is bounded as a function of the channel model. This is the continuous-space, safety-centred counterpart to our throughput-centred question.

### 3.3 Age, value and goal-oriented communication
- **AoI** (Kaul, Yates, Gruteser, INFOCOM 2012) and its successors **[known]**, including AoII (Age of Incorrect Information) and UoI / VoI variants. Survey: *Toward Goal-Oriented Communication in Multi-Agent Systems: an overview*, arXiv [2508.07720](https://arxiv.org/abs/2508.07720) **[abstract]**.
- **Delay-aware distributed motion planning** (arXiv 2511.18703) **[abstract]** accounts for the age of received information in consensus ADMM.
- **Safe distributed control with communication delays** (arXiv 2402.09382, IEEE TVT 2025) **[abstract]** predicts neighbours' states from received data plus AoI.
- **Event-triggered MARL under a bandwidth limit** (ETCNet, arXiv 2010.04978) **[abstract]**.

### 3.4 Bursty loss and Gilbert–Elliott in multi-robot systems
- **Decentralized multi-robot task allocation under degraded communication** (arXiv [2609.13711](https://arxiv.org/abs/2609.13711), Sep 2026) **[abstract]**. Benchmarks Bernoulli vs Gilbert–Elliott vs Rayleigh loss for *task allocation* (CBBA family). Burst loss hurts more.
- **Empirical MRTA under range restrictions** (IEEE 11181077) **[abstract]**. Argues bursts cause "prolonged miscoordination".
- **AgentComm-Bench** (arXiv 2603.20285) **[abstract]**. Uses a 2-state GE channel (Good 2% / Bad 95% loss) for embodied AI. Redundancy loses its advantage under bursts.
- **Vehicle platoons** (Albdairi, J. Adv. Transp. 2026) **[abstract]**. The i.i.d. loss assumption is "strongly nonconservative". At a mean burst length of 5, the required packet delivery ratio rises from 0.39 to 0.95.
- **Any-Com path planning** (Otte & Correll, ISER 2010) **[abstract]**. Notes that real wireless loss is not Poisson.

**Takeaway for RQ1:** "bursty loss is worse than i.i.d. at equal mean loss" has been shown for task allocation, platooning and embodied-AI benchmarks. **For MAPF it has not been shown** in anything I found, but the finding is *expected*. On its own it is a supporting result, not a headline contribution.

## 4. Resource audit (Phase 1 item 7)

| Resource | Access | License | Maintenance | Reproduction difficulty |
|---|---|---|---|---|
| POGEMA (`pogema` on PyPI) | ✅ Installed and ran here. 64 agents × 256 steps in **0.11 s**. | MIT (repo LICENSE, PyPI) | 1.4.0 released 2026-01-18 | Low. **Gotcha:** pins `numpy<=1.26.4` and `pydantic<=1.9.1`, so you need **Python ≤ 3.11**. It fails to build on 3.13. |
| pogema-toolbox | PyPI 0.1.1 (2024-09) | Apache-2.0 | Quiet since 2024-09 | Low to medium |
| pogema-benchmark | GitHub | Apache-2.0 | — | Medium (large eval configs) |
| Moving AI MAPF benchmark | Public maps | Free for research | Stable | Trivial |
| PIBT (pypibt, pibt2), LaCAM3 | GitHub | MIT (per READMEs) | Active author | Low |
| Learn to Follow | GitHub | MIT | — | Medium (needs pretrained weights / GPU for training; inference on CPU OK) |
| MAPF-GPT | GitHub | MIT | — | Medium (85M model inference: CPU slow, cheap GPU fine) |
| SCRIMP | GitHub | MIT | — | Medium to high (training heavy) |
| RHCR | GitHub | USC Research License (non-commercial) | — | Medium (C++) |
| League of Robot Runners start kit | GitHub | MIT | — | Medium |
| C1 / C2 / C7 code | **Not released** (C2 links a parameter repo only) | — | — | Would need reimplementation |

**Budget:** everything above runs on CPU. A $100 cap is ample. Only learned baselines (MAPF-GPT or Follower inference at N = 200, or any retraining) would justify a few hours of rented GPU, roughly $5–20.

## 5. Gap matrix

✓ = has it, ✗ = does not, ~ = partially.

| | Lifelong + throughput | Bursty (GE) loss | Per-tick budget | Who-transmits scheduler | Uses planning consequence (conflict / belief) | Non-learned, analyzable | Open code |
|---|---|---|---|---|---|---|---|
| C1 Cao 2026 | ✓ | ✗ | ✓ | ✓ (risk coverage) | ~ | ✗ | ✗ |
| C2 Bor-Yaliniz 2026 | ✗ | ✗ | ✗ | ✗ | ✓ (metric only) | ✓ | ~ |
| C3 DCC | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓ |
| C4 Padua thesis | ✗ | ✗ | ✗ (penalty) | ✓ (gate) | ~ | ✗ | ? |
| C5 IC-MAPF | ✗ | ✗ | ✗ | ✓ (conflict-triggered) | ✓ | ✓ | ✗ |
| C6 LC-MAPF | ✗ | ✗ (i.i.d. noise) | ✗ | ✗ | ✗ | ✗ | ? |
| C7 Sun 2026 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| **This project (target)** | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## 6. Consequences for the research questions

- **RQ1 (bursty vs i.i.d.).** Keep it, but as a *characterization* result. It is novel for MAPF, and expected given the MRTA and platoon evidence. Make it more interesting by asking *why*: the mechanism is that a burst creates a persistently inconsistent belief pair, so the useful quantity is the *joint* staleness of two conflicting agents, not the mean AoI.
- **RQ2 (AoI vs conflict risk).** C2 already defines an AoI-weighted priority-inconsistency metric. Reframe RQ2 as: *which pairwise staleness actually predicts blocked moves and throughput loss in lifelong MAPF?* That is measurable and not yet published.
- **RQ3 / RQ4 (value-based scheduling under a budget).** This must beat C1's risk-coverage idea, or be clearly orthogonal to it, *and* beat plain AoI and round-robin. The V2X literature (C8) predicts that risk × age beats age. If that only reproduces the V2X result in a new domain, the novelty is thin. See `02_novelty_feasibility.md` for the pilot result and a sharper angle.
- **RQ5 (generalization).** Standard. POGEMA maps (random, mazes, warehouse, cities), with N from 32 to 256.

## 7. What this review has not yet done

- No full systematic database search (Scopus / IEEE Xplore / ACM DL with a fixed query string and inclusion criteria). The search here was web plus arXiv-centric. **Do this before Phase 2 closes**, especially for IEEE Trans. Wireless Comm. / JSAC / ICC / Globecom papers on "AoI multi-robot" that do not use MAPF vocabulary.
- C1 and C7 were read only partially. Their results sections need a full PDF read.
- No check yet of SoCS / ICAPS / AAMAS 2026 proceedings or the League of Robot Runners 2025–26 reports for communication-aware entries.
- No check of the "PANAMA" paper (Dogru et al., Globecom Workshops 2025) that C2 builds on.
