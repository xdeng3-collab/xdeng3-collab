# Phase 2: Novelty and feasibility review, with pilot evidence

**Date:** 2026-12-07
**Inputs:**
- [`01_literature_review.md`](01_literature_review.md)
- Pilot experiments E1–E5: raw runs in [`pilot/results/*.jsonl`](pilot/results), full tables in [`pilot/results/summary.md`](pilot/results/summary.md).

## 0. Verdict

**Do not proceed with the original headline as written.** That headline is "risk-aware AoI scheduling beats fixed-rate, distance and AoI scheduling under a budget". Three reasons:

1. **Novelty is thin.** It is already crowded by four strands:
   - Cao et al. 2026 (C1): lifelong MAPF, bandwidth budget, risk-coverage sender selection.
   - Bor-Yaliniz et al. 2026 (C2): AoI coupled to MAPF priority conflicts. Its stated future work is AoI-aware scheduling.
   - V2X risk-weighted AoI (C8).
   - Channel-aware AoI scheduling over Gilbert–Elliott channels, a mature comms topic.
2. **The pilot does not support it.** Under a per-tick budget, risk × AoI scheduling was statistically indistinguishable from plain AoI and round-robin with perfect links. Under bursty links on the warehouse map it was **worse** than plain AoI (−24% ± 14%, worse in 5/5 seeds at a 25% budget).
3. **A stronger, less crowded question did show up in the pilot.** At equal packet loss, bursty links are far more damaging than i.i.d. links, and local sensing does not fix it. *No existing MAPF work measures this, and no MAPF method is designed for it.*

**Recommended pivot (needs your decision, see §5):**

> **Lifelong decentralized MAPF under bursty communication failures: a benchmark-grade characterization, plus a burst-robust coordination method.**
> The AoI framing stays, as the analysis lens and as one design axis, but it is no longer the whole contribution.

## 1. What the pilot is, and what it is not

**What it is.** `pilot/sim.py` is about 300 lines of numpy and Python. Each robot runs **PIBT on its own belief** of nearby robots and executes only its own move. Beliefs come from broadcasts of (position, goal, priority) and from sensing true positions within a radius. The physics *blocks* conflicting moves, as POGEMA does. Links are perfect, i.i.d. Bernoulli(p), or Gilbert–Elliott (stationary loss p, mean burst L). A budgeted scheduler may pick K senders per tick.

Why this planner: with complete, fresh beliefs, every robot computes the same PIBT plan, so throughput is the centralized PIBT value with **0 blocked moves** (verified). Any degradation is therefore caused purely by information quality. That makes it a clean probe for RQ1 and RQ2.

**Limitations. These are big; do not over-read the numbers.**
- It is my own planner, not POGEMA, Follower, MAPF-GPT or LC-MAPF. PIBT-on-belief is *maximally* dependent on belief consistency. Learned planners trained with local observation may degrade far less.
- One team size (N = 64). Two maps: random 32×32 at 20% obstacles, and a 33×45 warehouse. 400 ticks with 50 warm-up, 5 seeds per cell. Confidence intervals are wide, and some cells show bimodal "gridlock vs flowing" episodes.
- Broadcast over a single collision domain with unlimited range. No delay, only loss.
- The budgeted schedulers use the true positions of agents (privileged information).
- Lost-message recovery is naive: random back-off only. No dead reckoning, no acknowledgements, no re-planning on staleness.

## 2. Results

Throughput is tasks completed per tick, shown as mean ± 95% CI over 5 seeds. Paired differences use the same map and seed.

### RQ1: bursty vs i.i.d. loss at equal mean loss (E1, E3)

| map | p | GE L=5 vs i.i.d. | GE L=20 vs i.i.d. |
|---|---|---|---|
| random | 0.1 | −20% ± 11% (worse in 5/5) | −66% ± 21% (5/5) |
| random | 0.3 | −42% ± 37% (4/5) | −68% ± 7% (5/5) |
| random | 0.5 | −35% ± 10% (5/5) | −74% ± 3% (5/5) |
| warehouse | 0.1 | −9% ± 7% (5/5) | −44% ± 10% (5/5) |
| warehouse | 0.3 | −29% ± 27% (5/5) | −69% ± 6% (5/5) |
| warehouse | 0.5 | −35% ± 27% (5/5) | −70% ± 5% (5/5) |

Reference: perfect links give 2.37 (random) and 1.73 (warehouse).

**Sensing radius 3 (E3)** lets robots see neighbours' true positions three cells out:

| map | i.i.d. loss, p = 0.1 / 0.3 | GE (L = 20) vs i.i.d., p = 0.1 | GE (L = 20) vs i.i.d., p = 0.3 |
|---|---|---|---|
| random | within 7% of perfect | −38% ± 12% | −52% ± 12% |
| warehouse | within 5% of perfect | −38% ± 20% | −57% ± 7% |

Bursts were worse in 0/5 exceptions, i.e. every paired seed. The interpretation is that sensing replaces stale *positions*, but a burst hides *intent* (a new goal, hence a new priority and direction) for L ticks. That is the information local sensing cannot recover.

### RQ2: what staleness statistic explains the damage? (E4)

I added i.i.d. runs at p = 0.6–0.9 so that i.i.d. and GE could be compared at **equal mean AoI**. Then I fit throughput ~ log(1 + mean AoI among nearby pairs) + 1[GE].

| map | R² of log mean-AoI alone | Extra effect of GE at equal AoI |
|---|---|---|
| random | 0.65 | −0.27 ± 0.20 tasks/tick (significant, modest) |
| warehouse | 0.87 | −0.07 ± 0.08 (not significant) |

- Mean AoI among nearby pairs explains the damage better than either tail statistic I tried: the fraction of near pairs with age ≥ 3, and the fraction where staleness is mutual.
- **Most of the burst penalty is "bursts inflate AoI at equal loss".** At equal p, a GE link's mean age grows roughly in proportion to the burst length L, while an i.i.d. link's stays at p/(1−p) (E4: about 2.1 for GE at p = 0.1, L = 20, versus 0.11 for i.i.d.). The residual burst-specific penalty is small and depends on the map.
- That is good for the AoI framing (AoI is the right currency) but bad for "burstiness per se" as a headline.

### RQ3/RQ4: who should transmit under a budget? (E2)

| | random, no loss, K = 25% | warehouse, no loss, K = 25% | warehouse, GE, K = 25% |
|---|---|---|---|
| round-robin (fixed rate) | 1.70 ± 0.33 | 1.11 ± 0.20 | 0.52 ± 0.08 |
| random | 1.15 ± 0.46 | 0.73 ± 0.39 | 0.44 ± 0.21 |
| AoI-max | 1.51 ± 0.46 | 1.12 ± 0.20 | **0.56 ± 0.10** |
| risk-only (most neighbours) | 0.53 ± 0.59 | 0.20 ± 0.14 | 0.12 ± 0.12 |
| risk × AoI (age at nearby receivers) | 1.46 ± 0.34 | **1.27 ± 0.06** | 0.43 ± 0.09 |

- Risk-only scheduling starves isolated robots, whose ages explode into the hundreds. Throughput collapses. This is a known AoI pathology, and that baseline is a strawman.
- Risk × AoI does reduce nearby AoI with perfect links (2.9 vs 3.5 at K = 12.5%). On the warehouse map at K = 25% it is +16% ± 21% over AoI-max (better in 5/5 seeds), but that interval includes zero.
- Under GE loss it **re-selects senders whose nearby links are stuck in the Bad state**, because their age keeps growing. It wastes budget, and it is worse than AoI-max (warehouse, K = 25%: −24% ± 14%, 0/5). The fix is a channel-state-aware index (believed Good/Bad from ACK history). That idea is *well studied* in the AoI community (GE-channel AoI with POMDP/threshold policies, Whittle indices with unknown channels), so it is not a MAPF contribution by itself.
- Budget matters a lot. A 25% budget alone drops throughput from 2.37 to about 1.5–1.7 (random) and from 1.73 to about 1.1–1.3 (warehouse).

### A tempting quick fix does not work (E5)

I tried "AoI-gated planning": treat any neighbour whose information is ≥ τ ticks old as an immovable obstacle. It **reduced** throughput in almost every cell. Examples: warehouse, GE p = 0.3, from 0.42 to 0.23–0.27. Budgeted AoI scheduling with τ = 1 went from 1.12 to 0.04. Conservative avoidance trades collisions for gridlock. A burst-robust method has to be cleverer than "distrust stale agents".

## 3. Novelty map after the pilot

| Candidate contribution | Prior coverage | Pilot signal | Assessment |
|---|---|---|---|
| (a) Risk/AoI scheduling under a budget, as the main contribution | C1, C2-future, C8, GE-AoI literature | Weak or negative | **Drop as the headline.** Keep it as one baseline family. |
| (b) Bursty vs i.i.d. loss characterization for lifelong MAPF, at matched loss *and* matched AoI, across planners | None found for MAPF. LC-MAPF tests i.i.d. noise only. MRTA and platoon work show the general effect. | Strong (−38% to −74%) | **Novel but incremental alone.** Valuable as the empirical backbone: a "network layer for POGEMA" plus a multi-planner study. |
| (c) "Intent staleness" mechanism: sensing fixes positions but not intent | Not found | Supported (E3) | Promising analysis contribution. Motivates communicating *intent changes* (goal and priority events) rather than periodic state. |
| (d) A burst-robust decentralized coordination method (e.g. consistency-aware PIBT: rely on or push a neighbour only when *mutual* information freshness is established, plus event-triggered intent broadcasts with repetition sized to the expected burst length) | Not found. IC-MAPF and DCC are event-triggered over ideal channels. ADG/MCP are one-shot and plan-based. | Untested. Naive gating fails (E5), so the bar is real. | **The candidate method contribution.** High risk, high value. |
| (e) Combined scheduler: planning relevance × staleness × believed channel state | Parts known separately | Indirect (E2 failure mode) | Possible secondary contribution if (d) needs a MAC component. |

## 4. Revised research questions (proposal)

- **RQ1′.** How much does burstiness (GE mean burst L) degrade lifelong MAPF throughput at equal mean loss, and at equal mean AoI, for representative planner families? Families: belief-PIBT (rule-based), Follower and MAPF-GPT (learned, no communication), LC-MAPF or SCRIMP (learned communication).
- **RQ2′.** Which information is burst-critical: positions, goals/intent, or priorities? Does local sensing radius substitute for communication, and for which kind of information?
- **RQ3′.** Can a coordination protocol that is aware of mutual freshness, sending intent changes as events, recover most of the perfect-link throughput under bursts, at equal or lower message cost?
- **RQ4′.** Under a hard per-tick budget, does adding channel-state belief and planning relevance to an AoI index beat AoI-max and round-robin? This is now a secondary question.
- **RQ5.** Unchanged: generalization over POGEMA maps (random, mazes, warehouse, cities), N from 32 to 256, burst length, sensing radius and communication range.

## 5. Decisions I need from you

1. **Pivot or not.** Accept the pivot to (b) + (c) + (d), with (a) demoted to a baseline? Or keep scheduling as the core? My recommendation is to pivot. The pilot gives no reason to expect a positive scheduling headline, and C1 and C2 are close.
2. **Where the code lives.** It is currently in `aoi-lmapf/` on branch `claude/vibrant-hamilton-yrg89m` of your profile repository. A research project deserves its own private repository. I can create one (e.g. `aoi-lmapf`) if you want.
3. **Learned baselines.** Including Follower and MAPF-GPT inference at N ≤ 256 is CPU-feasible but slow. A few hours of rented GPU (≈ $5–20) would speed it up. OK within the $100 cap?

## 6. Phase 3 plan (if the pivot is accepted)

1. **Network layer on POGEMA (Python 3.11).** Add a wrapper with per-link Bernoulli and GE loss, delay, range and a per-tick budget. It exposes, to each agent, its *believed* view of others: positions, goals and priorities with timestamps. Unit-test that GE matches its stationary loss and mean burst length, and that i.i.d. matches its loss rate.
2. **Port belief-PIBT** onto it and reproduce the pilot's E1/E3/E4 trends. This is the cross-check that the pilot is not a simulator artefact.
3. **Plug in planners:**
   - Follower: no communication, only observation. This is a useful control: does burstiness matter at all for a planner that never communicates?
   - MAPF-GPT.
   - LC-MAPF, if code is released; otherwise SCRIMP, which needs retraining (the costliest item).
4. **Freeze the protocol before the main runs:**
   - Metrics: throughput (primary); messages and bytes; blocked moves; deadlock episodes; recovery time after a burst; AoI statistics.
   - Seeds: ≥ 10 per cell. Maps: the POGEMA test sets.
   - Statistics: paired differences with bootstrap CIs, Holm-corrected across planned comparisons.
5. **Method work (Phase 5):** consistency-aware PIBT plus event-triggered intent with burst-sized repetition. Compare against MCP/ADG-style execution and the GRU "predict the missing message" idea from C7.

**Compute estimate:** the pilot (640 runs) took under half an hour on 4 CPU cores, at $0. Phase 3–4 on POGEMA with ≥ 10 seeds × 4 maps × 4 team sizes × ~10 network cells × ~5 planners ≈ 8,000 runs. That is CPU-hours, not GPU, apart from learned-planner inference. Expected spend is well under $100.

## 7. Threats to validity (to revisit in Phase 7)

- **Planner dependence.** The damage could be specific to belief-PIBT. That is exactly why RQ1′ demands multiple planner families.
- **The GE parameterization** (loss is 0 in Good and 1 in Bad) is the harshest version. Real indoor Wi-Fi burst statistics should be grounded in measurement papers. Find warehouse AGV Wi-Fi traces, or at least published GE fits.
- **Privileged schedulers.** The pilot schedulers used true positions. A real MAC scheduler sees only reported, stale ones.
- **Throughput collapse.** It is partly gridlock caused by naive recovery. A stronger recovery rule could narrow the i.i.d.–GE gap. That is a threat to RQ1′'s magnitude, *and* it is the opportunity in (d).
