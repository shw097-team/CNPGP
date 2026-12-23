#!/usr/bin/env python3
"""Deterministic code-native procedural capabilities for CNPGP R8.

Implements the three previously DEFER capability gaps with dependency-free,
deterministic algorithms:

* ``terrain.generate`` -- deterministic value-noise heightmap generation.
* ``physics.simulate`` -- deterministic fixed-step ballistic trajectory.
* ``navigation.solve`` -- deterministic A* grid pathfinding.

All outputs are local structural artifacts (TEST_ENV_ONLY) and never claim
formal qualification or host attestation.
"""

from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import math
from pathlib import Path
from typing import Any


CLAIM_SCOPE = "TEST_ENV_ONLY_LOCAL_STRUCTURAL"


def canonical_digest(payload: Any) -> str:
    raw = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def _unit(seed: int, x: int, y: int, octave: int = 0) -> float:
    token = f"cnpgp-terrain-v1|{seed}|{x}|{y}|{octave}".encode("utf-8")
    return int.from_bytes(hashlib.sha256(token).digest()[:8], "big") / float(1 << 64)


def _smooth(t: float) -> float:
    return t * t * (3.0 - 2.0 * t)


def _value_noise(seed: int, x: float, y: float, scale: int, octave: int) -> float:
    gx, gy = x / scale, y / scale
    x0, y0 = math.floor(gx), math.floor(gy)
    tx, ty = _smooth(gx - x0), _smooth(gy - y0)
    v00 = _unit(seed, x0, y0, octave)
    v10 = _unit(seed, x0 + 1, y0, octave)
    v01 = _unit(seed, x0, y0 + 1, octave)
    v11 = _unit(seed, x0 + 1, y0 + 1, octave)
    top = v00 + (v10 - v00) * tx
    bottom = v01 + (v11 - v01) * tx
    return top + (bottom - top) * ty


def generate_terrain(seed: int, size: int = 16, max_height: float = 32.0) -> dict[str, Any]:
    """Generate a deterministic fractal value-noise heightmap."""
    if not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    if not isinstance(size, int) or size < 2 or size > 512:
        raise ValueError("size must be an integer in [2, 512]")
    if max_height <= 0 or max_height > 10000:
        raise ValueError("max_height must be positive and <= 10000")
    heights: list[list[float]] = []
    for y in range(size):
        row: list[float] = []
        for x in range(size):
            value = 0.0
            amplitude = 1.0
            total = 0.0
            scale = max(2, size // 4)
            for octave in range(4):
                value += _value_noise(seed, float(x), float(y), max(1, scale), octave) * amplitude
                total += amplitude
                amplitude *= 0.5
                scale = max(1, scale // 2)
            row.append(round(max_height * value / total, 4))
        heights.append(row)
    flat = [h for row in heights for h in row]
    body = {
        "capability_id": "terrain.generate",
        "seed": seed,
        "size": size,
        "max_height": max_height,
        "min": min(flat),
        "max": max(flat),
        "mean": round(sum(flat) / len(flat), 6),
        "heights": heights,
    }
    body["claim_scope"] = CLAIM_SCOPE
    body["digest"] = canonical_digest(body)
    return body


def simulate_projectile(
    vx: float = 10.0,
    vy: float = 20.0,
    gravity: float = -9.8,
    dt: float = 0.05,
    max_steps: int = 10000,
    start: tuple[float, float] = (0.0, 0.0),
) -> dict[str, Any]:
    """Deterministic semi-implicit Euler ballistic simulation until y <= 0."""
    if dt <= 0 or max_steps <= 0 or max_steps > 100000:
        raise ValueError("invalid dt/max_steps")
    if gravity >= 0:
        raise ValueError("gravity must be negative")
    if vy <= 0:
        raise ValueError("vy must be positive")
    x, y = float(start[0]), float(start[1])
    cur_vx, cur_vy = float(vx), float(vy)
    trace: list[dict[str, float]] = []
    t = 0.0
    for _ in range(max_steps):
        trace.append({"t": round(t, 6), "x": round(x, 6), "y": round(y, 6),
                      "vx": round(cur_vx, 6), "vy": round(cur_vy, 6)})
        cur_vy = cur_vy + gravity * dt
        x = x + cur_vx * dt
        y = y + cur_vy * dt
        t += dt
        if y <= 0.0:
            trace.append({"t": round(t, 6), "x": round(x, 6), "y": round(y, 6),
                          "vx": round(cur_vx, 6), "vy": round(cur_vy, 6)})
            break
    else:
        raise ValueError("simulation did not reach ground within max_steps")
    body = {
        "capability_id": "physics.simulate",
        "model": "semi_implicit_euler_ballistic",
        "params": {"vx": vx, "vy": vy, "gravity": gravity, "dt": dt, "start": list(start)},
        "steps": len(trace),
        "flight_time": round(t, 6),
        "landing_x": round(x, 6),
        "max_height": round(max(p["y"] for p in trace), 6),
        "trace": trace,
    }
    body["claim_scope"] = CLAIM_SCOPE
    body["digest"] = canonical_digest(body)
    return body


def solve_navigation(
    grid: list[str],
    start: tuple[int, int],
    goal: tuple[int, int],
) -> dict[str, Any]:
    """Deterministic 4-neighbour A* pathfinding over a text grid."""
    if not grid or not grid[0]:
        raise ValueError("grid must be non-empty")
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise ValueError("grid must be rectangular")
    rows, cols = len(grid), width

    def open_cell(p: tuple[int, int]) -> bool:
        r, c = p
        return 0 <= r < rows and 0 <= c < cols and grid[r][c] != "#"

    if not open_cell(start) or not open_cell(goal):
        raise ValueError("start/goal must be open cells")
    if start == goal:
        body = {"capability_id": "navigation.solve", "found": True,
                "path": [list(start)], "cost": 0, "visited": 1}
        body["digest"] = canonical_digest(body)
        body["claim_scope"] = CLAIM_SCOPE
        return body

    def h(p: tuple[int, int]) -> int:
        return abs(p[0] - goal[0]) + abs(p[1] - goal[1])

    frontier: list[tuple[int, int, tuple[int, int]]] = [(h(start), 0, start)]
    came: dict[tuple[int, int], tuple[int, int] | None] = {start: None}
    gscore: dict[tuple[int, int], int] = {start: 0}
    visited = 0
    while frontier:
        _, g, cur = heapq.heappop(frontier)
        if g != gscore.get(cur):
            continue
        visited += 1
        if cur == goal:
            path: list[list[int]] = []
            node: tuple[int, int] | None = cur
            while node is not None:
                path.append([node[0], node[1]])
                node = came[node]
            path.reverse()
            body = {"capability_id": "navigation.solve", "found": True,
                    "path": path, "cost": g, "visited": visited}
            body["digest"] = canonical_digest(body)
            body["claim_scope"] = CLAIM_SCOPE
            return body
        r, c = cur
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nxt = (r + dr, c + dc)
            if not open_cell(nxt):
                continue
            ng = g + 1
            if ng < gscore.get(nxt, 1 << 60):
                gscore[nxt] = ng
                came[nxt] = cur
                heapq.heappush(frontier, (ng + h(nxt), ng, nxt))
    body = {"capability_id": "navigation.solve", "found": False,
            "path": [], "cost": None, "visited": visited}
    body["claim_scope"] = CLAIM_SCOPE
    body["digest"] = canonical_digest(body)
    return body


def _main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    t = sub.add_parser("terrain")
    t.add_argument("--seed", type=int, required=True)
    t.add_argument("--size", type=int, default=16)
    t.add_argument("--max-height", type=float, default=32.0)
    t.add_argument("--out")
    p = sub.add_parser("physics")
    p.add_argument("--vx", type=float, default=10.0)
    p.add_argument("--vy", type=float, default=20.0)
    p.add_argument("--gravity", type=float, default=-9.8)
    p.add_argument("--dt", type=float, default=0.05)
    p.add_argument("--out")
    n = sub.add_parser("navigation")
    n.add_argument("--grid", required=True, help="rows separated by '/'")
    n.add_argument("--start", required=True, help="r,c")
    n.add_argument("--goal", required=True, help="r,c")
    n.add_argument("--out")
    args = parser.parse_args(argv)
    if args.command == "terrain":
        result = generate_terrain(args.seed, args.size, args.max_height)
    elif args.command == "physics":
        result = simulate_projectile(args.vx, args.vy, args.gravity, args.dt)
    else:
        grid = args.grid.split("/")
        sr, sc = (int(x) for x in args.start.split(","))
        gr, gc = (int(x) for x in args.goal.split(","))
        result = solve_navigation(grid, (sr, sc), (gr, gc))
    text = json.dumps(result, ensure_ascii=False, sort_keys=True)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
