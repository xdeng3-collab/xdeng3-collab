"""Run the pilot experiment grid in parallel and write raw results to results/*.jsonl.

E1 (RQ1): every agent broadcasts every tick; vary loss model and stationary loss p.
E2 (RQ4): only a fraction of agents may transmit per tick; compare who-transmits policies.
E3 (sensitivity): E1 core cells with a larger sensing radius.
E5: AoI-gated planning (stale neighbours treated as obstacles).
E4 (RQ2): high-p i.i.d. loss, so i.i.d. and GE can be compared at equal mean AoI.
"""
from __future__ import annotations

import itertools
import json
import os
import sys
from dataclasses import asdict
from multiprocessing import Pool

from sim import Config, run

SEEDS = range(5)
MAPS = ["random", "warehouse"]


def e1():
    for mp, s in itertools.product(MAPS, SEEDS):
        yield Config(map=mp, seed=s, policy="all")
        for p in (0.1, 0.3, 0.5):
            yield Config(map=mp, seed=s, policy="all", loss="iid", p=p)
            for b in (5.0, 20.0):
                yield Config(map=mp, seed=s, policy="all", loss="ge", p=p, burst=b)


def e2():
    for mp, s, budget in itertools.product(MAPS, SEEDS, (0.125, 0.25)):
        for pol in ("roundrobin", "random", "aoi", "risk", "riskaoi"):
            yield Config(map=mp, seed=s, policy=pol, budget=budget)
            yield Config(map=mp, seed=s, policy=pol, budget=budget, loss="ge", p=0.3, burst=10.0)


def e3():
    for mp, s in itertools.product(MAPS, SEEDS):
        yield Config(map=mp, seed=s, policy="all", sense=3)
        for p in (0.1, 0.3):
            yield Config(map=mp, seed=s, policy="all", sense=3, loss="iid", p=p)
            yield Config(map=mp, seed=s, policy="all", sense=3, loss="ge", p=p, burst=20.0)


def e4():
    """i.i.d. loss at high p, to compare iid and GE at *matched mean AoI* instead of matched p."""
    for mp, s in itertools.product(MAPS, SEEDS):
        for p in (0.1, 0.3, 0.5, 0.6, 0.7, 0.8, 0.9):
            yield Config(map=mp, seed=s, policy="all", loss="iid", p=p)
        for p in (0.1, 0.3):
            for b in (5.0, 20.0):
                yield Config(map=mp, seed=s, policy="all", loss="ge", p=p, burst=b)


def e5():
    """AoI-gated planning: treat stale neighbours as obstacles. Same loss cells as E1/E4."""
    for mp, s in itertools.product(MAPS, SEEDS):
        for tau in (1, 2, 4):
            for p in (0.1, 0.3):
                yield Config(map=mp, seed=s, policy="all", loss="iid", p=p, stale_tau=tau)
                yield Config(map=mp, seed=s, policy="all", loss="ge", p=p, burst=20.0, stale_tau=tau)
            yield Config(map=mp, seed=s, policy="aoi", budget=0.25, stale_tau=tau)
            yield Config(map=mp, seed=s, policy="aoi", budget=0.25, loss="ge", p=0.3, burst=10.0,
                         stale_tau=tau)


def job(cfg: Config):
    return {"config": asdict(cfg), "result": run(cfg)}


if __name__ == "__main__":
    which = sys.argv[1:] or ["e1", "e2", "e3", "e4", "e5"]
    os.makedirs("results", exist_ok=True)
    with Pool(os.cpu_count()) as pool:
        for name in which:
            cfgs = list(globals()[name]())
            with open(f"results/{name}.jsonl", "w") as f:
                for rec in pool.imap(job, cfgs, chunksize=1):
                    f.write(json.dumps(rec) + "\n")
            print(name, len(cfgs), "runs done", flush=True)
