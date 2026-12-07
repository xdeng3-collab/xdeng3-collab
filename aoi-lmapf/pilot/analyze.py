"""Summarize pilot results: mean ± 95% CI over seeds, plus paired comparisons."""
from __future__ import annotations

import json
import sys
from collections import defaultdict

import numpy as np

T95 = {2: 12.71, 3: 4.30, 4: 3.18, 5: 2.78, 6: 2.57, 8: 2.36, 10: 2.26}


def load(name):
    with open(f"results/{name}.jsonl") as f:
        return [json.loads(line) for line in f]


def ci(x):
    x = np.asarray(x, float)
    if len(x) < 2:
        return x.mean(), 0.0
    return x.mean(), T95.get(len(x), 2.0) * x.std(ddof=1) / np.sqrt(len(x))


def table(recs, keyf, metrics=("throughput", "blocked_per_step", "mean_aoi_near")):
    groups = defaultdict(list)
    for r in recs:
        groups[keyf(r["config"])].append(r)
    rows = []
    for k in sorted(groups):
        g = groups[k]
        cells = []
        for mtr in metrics:
            m, h = ci([r["result"][mtr] for r in g])
            cells.append(f"{m:.3f} ± {h:.3f}")
        rows.append((k, len(g), cells))
    head = "| config | n | " + " | ".join(metrics) + " |"
    print(head)
    print("|" + "---|" * (len(metrics) + 2))
    for k, n, cells in rows:
        print(f"| {k} | {n} | " + " | ".join(cells) + " |")
    print()
    return groups


def paired(recs, a_pred, b_pred, label, metric="throughput"):
    """Paired difference (b - a) over matching (map, seed, other fields)."""
    by = defaultdict(dict)
    for r in recs:
        c = r["config"]
        key = (c["map"], c["seed"], c.get("budget"), c.get("p"), c.get("sense"))
        if a_pred(c):
            by[key]["a"] = r["result"][metric]
        if b_pred(c):
            by[key]["b"] = r["result"][metric]
    d = [v["b"] - v["a"] for v in by.values() if "a" in v and "b" in v]
    rel = [(v["b"] - v["a"]) / v["a"] for v in by.values() if "a" in v and "b" in v and v["a"] > 0]
    m, h = ci(d)
    mr, hr = ci(rel)
    print(f"- {label}: Δ{metric} = {m:+.3f} ± {h:.3f} (relative {100*mr:+.1f}% ± {100*hr:.1f}%), "
          f"n={len(d)} pairs, b>a in {sum(x > 0 for x in d)}/{len(d)}")


def main(which):
    if "e1" in which:
        print("## E1: loss model vs stationary loss (all agents broadcast every tick)\n")
        recs = load("e1")
        for mp in ("random", "warehouse"):
            print(f"### map = {mp}\n")
            sub = [r for r in recs if r["config"]["map"] == mp]
            table(sub, lambda c: (f"{c['loss']:>4} p={c['p']:.1f}" +
                                  (f" L={c['burst']:.0f}" if c["loss"] == "ge" else "")))
        print("Paired: GE vs i.i.d. at equal p (same map/seed)\n")
        for mp in ("random", "warehouse"):
            for p in (0.1, 0.3, 0.5):
                for L in (5.0, 20.0):
                    sub = [r for r in recs if r["config"]["map"] == mp and r["config"]["p"] == p]
                    paired(sub, lambda c: c["loss"] == "iid",
                           lambda c, L=L: c["loss"] == "ge" and c["burst"] == L,
                           f"{mp} p={p} GE(L={L:.0f}) vs iid")
        print()
    if "e2" in which:
        print("## E2: who transmits under a per-tick budget\n")
        recs = load("e2")
        for mp in ("random", "warehouse"):
            for lossname in ("none", "ge"):
                print(f"### map = {mp}, loss = {lossname}\n")
                sub = [r for r in recs if r["config"]["map"] == mp and r["config"]["loss"] == lossname]
                table(sub, lambda c: f"budget={c['budget']:.3f} {c['policy']}")
        print("Paired comparisons (same map/seed/budget/loss)\n")
        for mp in ("random", "warehouse"):
            for lossname in ("none", "ge"):
                for budget in (0.125, 0.25):
                    sub = [r for r in recs if r["config"]["map"] == mp and r["config"]["loss"] == lossname
                           and r["config"]["budget"] == budget]
                    for base in ("roundrobin", "aoi", "risk"):
                        paired(sub, lambda c, b=base: c["policy"] == b, lambda c: c["policy"] == "riskaoi",
                               f"{mp} {lossname} budget={budget} riskaoi vs {base}")
        print()
    if "e3" in which:
        print("## E3: sensitivity, sensing radius 3\n")
        recs = load("e3")
        for mp in ("random", "warehouse"):
            print(f"### map = {mp}\n")
            sub = [r for r in recs if r["config"]["map"] == mp]
            table(sub, lambda c: (f"{c['loss']:>4} p={c['p']:.1f}" +
                                  (f" L={c['burst']:.0f}" if c["loss"] == "ge" else "")))
        for mp in ("random", "warehouse"):
            for p in (0.1, 0.3):
                sub = [r for r in recs if r["config"]["map"] == mp and r["config"]["p"] == p]
                paired(sub, lambda c: c["loss"] == "iid", lambda c: c["loss"] == "ge",
                       f"sense=3 {mp} p={p} GE(L=20) vs iid")


def main2(which):
    if "e4" in which:
        print("## E4: is it burstiness, or just higher mean AoI?\n")
        recs = load("e4")
        metrics = ("throughput", "mean_aoi_near", "stale_near_frac", "mutual_stale_near_frac")
        for mp in ("random", "warehouse"):
            print(f"### map = {mp}\n")
            sub = [r for r in recs if r["config"]["map"] == mp]
            table(sub, lambda c: (f"{c['loss']:>4} p={c['p']:.1f}" +
                                  (f" L={c['burst']:.0f}" if c["loss"] == "ge" else "")), metrics)
        # Pooled per-run regressions of throughput on candidate staleness statistics.
        print("Per-map linear fits over all E4 runs (R^2 of throughput ~ a + b*x):\n")
        for mp in ("random", "warehouse"):
            sub = [r["result"] for r in recs if r["config"]["map"] == mp]
            y = np.array([r["throughput"] for r in sub])
            for x_name in ("mean_aoi_near", "stale_near_frac", "mutual_stale_near_frac"):
                for tf, lab in ((lambda v: v, ""), (np.log1p, "log1p ")):
                    x = tf(np.array([r[x_name] for r in sub]))
                    r2 = np.corrcoef(x, y)[0, 1] ** 2
                    print(f"- {mp}: {lab}{x_name}: R^2 = {r2:.2f}")
            # Add a loss-type indicator: does burstiness explain residual variance at fixed AoI?
            x = np.log1p(np.array([r["mean_aoi_near"] for r in sub]))
            g = np.array([1.0 if c["config"]["loss"] == "ge" else 0.0 for c in recs
                          if c["config"]["map"] == mp])
            X = np.c_[np.ones_like(x), x, g]
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            res = y - X @ beta
            s2 = res @ res / (len(y) - 3)
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            print(f"- {mp}: throughput ~ log1p(AoI_near) + GE: GE coef = {beta[2]:+.3f} ± {1.96*se[2]:.3f} "
                  f"(95% CI), AoI coef = {beta[1]:+.3f}")
        print()
    if "e5" in which:
        print("## E5: AoI-gated planning (stale neighbours treated as obstacles)\n")
        recs = load("e5")
        base = load("e1") + load("e2")
        for mp in ("random", "warehouse"):
            print(f"### map = {mp}\n")
            sub = [r for r in recs + base if r["config"]["map"] == mp and
                   (r["config"]["policy"] == "all" and r["config"]["p"] in (0.1, 0.3)
                    and r["config"]["burst"] in (20.0,) or r["config"]["policy"] == "all"
                    and r["config"]["loss"] == "iid" and r["config"]["p"] in (0.1, 0.3)
                    or r["config"]["policy"] == "aoi" and r["config"]["budget"] == 0.25)]
            table(sub, lambda c: (f"{c['policy']:>3} {c['loss']:>4} p={c['p']:.1f} "
                                  f"tau={c.get('stale_tau', 0)}"))


if __name__ == "__main__":
    args = sys.argv[1:] or ["e1", "e2", "e3", "e4", "e5"]
    main(args)
    main2(args)
