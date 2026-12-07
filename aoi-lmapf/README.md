# AoI-aware communication for lifelong MAPF under bursty network failures

Working title, Chinese: 突发网络故障下，基于信息时效性的持续多机器人路径规划与通信调度。

This folder holds Phases 1–2 (literature review, novelty and feasibility review) and a
small pilot simulation. The research direction is a **candidate, not a confirmed
contribution**.

| File | What it is |
|---|---|
| [`01_literature_review.md`](01_literature_review.md) | Closest prior work, a gap matrix, and a resource audit (licenses, maintenance, install gotchas). |
| [`02_novelty_feasibility.md`](02_novelty_feasibility.md) | Pilot results, the go/no-go call, revised research questions, and the next-phase plan. |
| [`pilot/sim.py`](pilot/sim.py) | Self-contained pilot simulator: PIBT on beliefs, i.i.d. / Gilbert–Elliott links, per-tick budget. |
| [`pilot/run_pilot.py`](pilot/run_pilot.py) | Experiment grid (E1–E4), run in parallel; raw output in `pilot/results/*.jsonl`. |
| [`pilot/analyze.py`](pilot/analyze.py) | Mean ± 95% CI over seeds, plus paired comparisons. Output is in `pilot/results/summary.md`. |

Reproduce (CPU only; under half an hour on 4 cores):

```bash
cd aoi-lmapf/pilot && python3 run_pilot.py && python3 analyze.py > results/summary.md
```

The pilot depends only on `numpy`. POGEMA, the intended Phase 3 testbed, needs Python ≤ 3.11
because of its numpy/pydantic pins. See the resource audit.
