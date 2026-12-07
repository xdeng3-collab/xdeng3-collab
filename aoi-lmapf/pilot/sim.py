"""Pilot simulator: decentralized lifelong MAPF with lossy, budgeted communication.

Purpose: a cheap go/no-go check for RQ1 (bursty vs i.i.d. loss) and RQ4 (who should
transmit under a budget). It is NOT the final testbed; see ../README.md for caveats.

Model ("PIBT on beliefs")
-------------------------
* 4-connected grid, actions {stay, N, S, E, W}. Lifelong: on reaching its goal an agent
  immediately gets a new uniformly random free goal.
* Every agent i keeps a belief about each other agent j: last reported position, goal and
  goal-assignment tick, plus the tick of that report. Agents also *sense* the true
  positions (not goals) of agents within `sense` cells (default 1, i.e. adjacent cells).
* Each tick, agent i runs PIBT (Okumura et al., AIJ 2022) on its belief, restricted to the
  agents it believes are within `plan_radius` of itself, and executes only its own move.
  With fresh, complete information nearby agents see nearly the same local picture, so
  their PIBT solutions mostly agree; stale or missing information makes them disagree.
* Physical execution is the ground truth: vertex conflicts, swaps and moves into an agent
  that stays are *blocked* (the mover stays), as in POGEMA's collision handling.
* Communication at the end of each tick: a scheduler chooses up to K senders (K = N for
  "all"). A transmission is a broadcast of (position, goal, assignment tick); every directed
  link drops it independently of other links, by its own loss process:
    none : perfect;
    iid  : Bernoulli(p) per packet;
    ge   : Gilbert-Elliott chain per link, stationary loss p, mean Bad sojourn `burst`
           ticks (all packets lost in Bad, none in Good).
  So at equal p, iid and ge lose the same fraction of packets; only the burstiness differs.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass, asdict

import numpy as np

MOVES = ((0, 0), (-1, 0), (1, 0), (0, 1), (0, -1))


def make_random_map(size: int, density: float, rng: np.random.Generator) -> np.ndarray:
    """Random obstacles; keep the largest 4-connected free component. True = free."""
    while True:
        free = rng.random((size, size)) >= density
        comp = -np.ones((size, size), int)
        best, best_n, cid = -1, 0, 0
        for s in zip(*np.nonzero(free)):
            if comp[s] >= 0:
                continue
            q, k = deque([s]), 0
            comp[s] = cid
            while q:
                r, c = q.popleft()
                k += 1
                for dr, dc in MOVES[1:]:
                    rr, cc = r + dr, c + dc
                    if 0 <= rr < size and 0 <= cc < size and free[rr, cc] and comp[rr, cc] < 0:
                        comp[rr, cc] = cid
                        q.append((rr, cc))
            if k > best_n:
                best, best_n = cid, k
            cid += 1
        if best_n > 0.6 * size * size * (1 - density):
            return comp == best


def make_warehouse_map() -> np.ndarray:
    """Warehouse-like map: 2x6 shelf blocks separated by 1-wide aisles."""
    h, w = 33, 45
    free = np.ones((h, w), bool)
    for r0 in range(3, h - 3, 3):
        for c0 in range(4, w - 4, 7):
            free[r0:r0 + 2, c0:c0 + 6] = False
    return free


@dataclass
class Config:
    map: str = "random"        # random | warehouse
    size: int = 32
    density: float = 0.2
    agents: int = 64
    steps: int = 400
    warmup: int = 50           # ticks excluded from metrics
    sense: int = 1             # true positions sensed within this Manhattan radius
    plan_radius: int = 10      # local PIBT includes agents believed within this radius
    policy: str = "all"        # all | none | roundrobin | random | aoi | risk | riskaoi
    budget: float = 1.0        # fraction of agents that may transmit per tick
    loss: str = "none"         # none | iid | ge
    p: float = 0.0             # stationary per-packet loss probability
    burst: float = 10.0        # GE mean Bad-state duration in ticks
    risk_radius: int = 4
    stale_tau: int = 0         # >0: plan around agents whose info is >= tau ticks old as
                               # immovable obstacles (AoI-gated planning); 0 = off
    seed: int = 0


class World:
    def __init__(self, cfg: Config):
        self.cfg = cfg
        self.rng = np.random.default_rng(cfg.seed)
        self.free = make_warehouse_map() if cfg.map == "warehouse" else \
            make_random_map(cfg.size, cfg.density, self.rng)
        self.h, self.w = self.free.shape
        self.cells = [tuple(int(x) for x in c) for c in np.argwhere(self.free)]
        self.nbrs = {c: [(c[0] + dr, c[1] + dc) for dr, dc in MOVES
                         if 0 <= c[0] + dr < self.h and 0 <= c[1] + dc < self.w
                         and self.free[c[0] + dr, c[1] + dc]] for c in self.cells}
        self.dist_cache: dict = {}

    def dist(self, goal):
        d = self.dist_cache.get(goal)
        if d is None:
            d = {goal: 0}
            q = deque([goal])
            while q:
                c = q.popleft()
                for nb in self.nbrs[c]:
                    if nb not in d:
                        d[nb] = d[c] + 1
                        q.append(nb)
            self.dist_cache[goal] = d
        return d

    def random_cell(self):
        return self.cells[self.rng.integers(len(self.cells))]


def tie_value(seed: int, cell) -> float:
    """Deterministic per-(agent, cell) tie-break, identical for every planner."""
    x = (seed * 1000003 + cell[0] * 7919 + cell[1] * 104729) & 0xFFFFFFFF
    x ^= x >> 13
    x = (x * 0x5BD1E995) & 0xFFFFFFFF
    return (x & 0xFFFF) / 65536.0


def pibt(world: World, pos, goal, prio, seeds, static=frozenset()):
    """PIBT one-step planner over the agents in `pos` (dict id -> cell).
    Agents in `static` are treated as immovable obstacles (never pushed)."""
    order = sorted(pos, key=lambda a: -prio[a])
    occ_now = {c: a for a, c in pos.items()}
    nxt: dict = {}
    occ_next: dict = {}

    def solve(a, parent):
        d = world.dist(goal[a])
        cands = sorted(world.nbrs[pos[a]],
                       key=lambda c: (d.get(c, 10 ** 6), tie_value(seeds[a], c)))
        for c in cands:
            if c in occ_next:
                continue
            if parent is not None and c == pos[parent]:
                continue  # no swap with the agent pushing us
            b = occ_now.get(c)
            if b in static:
                continue
            if b is not None and b != a and b in nxt and nxt[b] == pos[a]:
                continue  # swap with an already-planned agent
            nxt[a] = c
            occ_next[c] = a
            if b is not None and b != a and b not in nxt:
                if not solve(b, a):
                    continue  # b stays on c (it re-reserved c); try next candidate
            return True
        nxt[a] = pos[a]
        occ_next[pos[a]] = a
        return False

    for a in static:
        nxt[a] = pos[a]
        occ_next[pos[a]] = a
    for a in order:
        if a not in nxt:
            solve(a, None)
    return nxt


def run(cfg: Config) -> dict:
    W = World(cfg)
    rng = W.rng
    n = cfg.agents
    idx = rng.choice(len(W.cells), n, replace=False)
    pos = [W.cells[k] for k in idx]
    goal = [W.random_cell() for _ in range(n)]
    asg = [0] * n
    seeds = [int(s) for s in rng.integers(1 << 30, size=n)]

    # Beliefs bel_*[i, j], initialised by a perfect broadcast at t = 0.
    bel_pos = np.array([pos for _ in range(n)])            # (i, j, 2)
    bel_goal = np.array([goal for _ in range(n)])
    bel_asg = np.zeros((n, n), int)
    bel_t = np.zeros((n, n), int)
    heard = np.ones((n, n), bool) if cfg.policy != "none" else np.eye(n, dtype=bool)

    bad = np.zeros((n, n), bool)
    if cfg.loss == "ge" and cfg.p > 0:
        p_bg = 1.0 / cfg.burst
        p_gb = cfg.p * p_bg / (1.0 - cfg.p)
        bad = rng.random((n, n)) < cfg.p
    K = {"all": n, "none": 0}.get(cfg.policy, max(1, int(round(cfg.budget * n))))
    rr_ptr = 0
    m = dict(done=0, blocked=0, msgs=0, deliv=0, aoi=0.0, aoi_near=0.0, near_pairs=0, ticks=0,
             stale_near=0, sym_stale_near=0)
    eye = np.eye(n, dtype=bool)

    was_blocked = [False] * n
    for t in range(cfg.steps):
        P = np.array(pos)
        true_dist = np.abs(P[:, None, :] - P[None, :, :]).sum(-1)
        intend = list(pos)
        for i in range(n):
            bp = bel_pos[i].copy()
            sensed = true_dist[i] <= cfg.sense
            bp[sensed] = P[sensed]
            bdist = np.abs(bp - P[i]).sum(-1)
            lpos, lgoal, lprio, lseed = {i: pos[i]}, {i: goal[i]}, {i: t - asg[i]}, {i: seeds[i]}
            occupied = {pos[i]}
            static = set()
            for j in np.nonzero(bdist <= cfg.plan_radius)[0]:
                if j == i:
                    continue
                c = (int(bp[j][0]), int(bp[j][1]))
                if c in occupied:
                    continue  # stale beliefs can put two agents in one cell
                occupied.add(c)
                lpos[j] = c
                if heard[i, j]:
                    lgoal[j] = (int(bel_goal[i, j][0]), int(bel_goal[i, j][1]))
                    a_t = bel_asg[i, j]
                    if cfg.stale_tau > 0 and t - bel_t[i, j] >= cfg.stale_tau:
                        static.add(j)  # do not trust (or push) an agent we know is stale
                else:  # sensed but never heard from: unknown intent, treat as an obstacle
                    lgoal[j], a_t = c, t
                    static.add(j)
                lprio[j] = (t - a_t) + 1e-3 * ((j * 7919) % 1000) / 1000.0
                lseed[j] = seeds[j]
            lprio[i] += 1e-3 * ((i * 7919) % 1000) / 1000.0
            intend[i] = pibt(W, lpos, lgoal, lprio, lseed, static)[i]
            # Random back-off after a blocked move (ALOHA-style) to break livelock.
            if was_blocked[i] and intend[i] != pos[i] and rng.random() < 0.5:
                intend[i] = pos[i]

        # Physical execution: block conflicting moves until stable.
        new = list(intend)
        moving = [new[a] != pos[a] for a in range(n)]
        where = {pos[a]: a for a in range(n)}
        changed = True
        while changed:
            changed = False
            cnt: dict = {}
            for c in new:
                cnt[c] = cnt.get(c, 0) + 1
            for a in range(n):
                if not moving[a]:
                    continue
                b = where.get(new[a])
                conflict = cnt[new[a]] > 1
                if b is not None and b != a and (not moving[b] or new[b] == pos[a]):
                    conflict = True
                if conflict:
                    new[a] = pos[a]
                    moving[a] = False
                    changed = True
                    if t >= cfg.warmup:
                        m["blocked"] += 1
        was_blocked = [intend[a] != pos[a] and new[a] == pos[a] for a in range(n)]
        pos = new
        for a in range(n):
            if pos[a] == goal[a]:
                if t >= cfg.warmup:
                    m["done"] += 1
                goal[a] = W.random_cell()
                asg[a] = t + 1

        # Communication at the end of tick t; beliefs are used at tick t + 1.
        P = np.array(pos)
        dd = np.abs(P[:, None, :] - P[None, :, :]).sum(-1)
        near = (dd <= cfg.risk_radius) & ~eye                      # (receiver i, sender j)
        age = (t + 1 - bel_t).astype(float)
        age[eye] = 0.0
        if cfg.policy == "all":
            senders = np.arange(n)
        elif cfg.policy == "none":
            senders = np.arange(0)
        elif cfg.policy == "roundrobin":
            senders = (rr_ptr + np.arange(K)) % n
            rr_ptr = (rr_ptr + K) % n
        elif cfg.policy == "random":
            senders = rng.choice(n, K, replace=False)
        else:
            if cfg.policy == "aoi":
                score = age.mean(0)                   # mean age of j's info at all receivers
            elif cfg.policy == "risk":
                score = near.sum(0).astype(float)     # how many agents are near j
            elif cfg.policy == "riskaoi":
                score = (age * near).sum(0)           # age of j's info at nearby receivers
            else:
                raise ValueError(cfg.policy)
            senders = np.argsort(-(score + 1e-9 * rng.random(n)))[:K]
        if len(senders):
            if cfg.loss == "iid" and cfg.p > 0:
                ok = rng.random((n, len(senders))) >= cfg.p
            elif cfg.loss == "ge" and cfg.p > 0:
                ok = ~bad[:, senders]
            else:
                ok = np.ones((n, len(senders)), bool)
            ok[senders, np.arange(len(senders))] = True
            ii, ss = np.nonzero(ok)
            jj = senders[ss]
            bel_pos[ii, jj] = P[jj]
            bel_goal[ii, jj] = np.array(goal)[jj]
            bel_asg[ii, jj] = np.array(asg)[jj]
            bel_t[ii, jj] = t + 1
            heard[ii, jj] = True
            if t >= cfg.warmup:
                m["msgs"] += len(senders)
                m["deliv"] += len(ii) - len(senders)
        if cfg.loss == "ge" and cfg.p > 0:
            u = rng.random((n, n))
            bad = np.where(bad, u >= p_bg, u < p_gb)
        if t >= cfg.warmup:
            age = (t + 1 - bel_t).astype(float)
            age[eye] = 0.0
            m["aoi"] += age.sum() / (n * (n - 1))
            m["aoi_near"] += (age * near).sum()
            m["near_pairs"] += int(near.sum())
            stale = (age >= 3) & near
            m["stale_near"] += int(stale.sum())
            m["sym_stale_near"] += int((stale & stale.T).sum())  # both directions stale
            m["ticks"] += 1

    T = m["ticks"]
    return {
        "throughput": m["done"] / T,
        "blocked_per_step": m["blocked"] / T,
        "msgs_per_step": m["msgs"] / T,
        "deliveries_per_step": m["deliv"] / T,
        "mean_aoi": m["aoi"] / T,
        "mean_aoi_near": m["aoi_near"] / max(1, m["near_pairs"]),
        # Fraction of nearby (receiver, sender) pairs whose information is >= 3 ticks old,
        # and fraction where the staleness is mutual. A tail measure, unlike the mean.
        "stale_near_frac": m["stale_near"] / max(1, m["near_pairs"]),
        "mutual_stale_near_frac": m["sym_stale_near"] / max(1, m["near_pairs"]),
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for f, v in asdict(Config()).items():
        ap.add_argument(f"--{f.replace('_', '-')}", type=type(v), default=v)
    cfg = Config(**vars(ap.parse_args()))
    print(json.dumps({"config": asdict(cfg), "result": run(cfg)}))
