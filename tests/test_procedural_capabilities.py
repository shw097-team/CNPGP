from cnpgp.procedural import (
    canonical_digest,
    generate_terrain,
    simulate_projectile,
    solve_navigation,
)


def test_terrain_generate_deterministic_and_seed_sensitive():
    a = generate_terrain(1337, size=8, max_height=16.0)
    b = generate_terrain(1337, size=8, max_height=16.0)
    c = generate_terrain(1338, size=8, max_height=16.0)
    assert a == b
    assert a["digest"] == b["digest"] == canonical_digest({k: v for k, v in a.items() if k != "digest"})
    assert a["digest"] != c["digest"]
    assert len(a["heights"]) == 8 and len(a["heights"][0]) == 8
    assert 0.0 <= a["min"] <= a["mean"] <= a["max"] <= 16.0


def test_terrain_rejects_invalid_inputs():
    for kwargs in ({"seed": 1, "size": 1}, {"seed": 1, "size": 4, "max_height": 0}):
        try:
            generate_terrain(**kwargs)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {kwargs}")


def test_physics_simulate_deterministic_and_progresses_to_landing():
    a = simulate_projectile(10.0, 20.0, -9.8, 0.05)
    b = simulate_projectile(10.0, 20.0, -9.8, 0.05)
    assert a == b
    assert a["steps"] == len(a["trace"]) and a["steps"] > 10
    assert a["landing_x"] > 0 and a["max_height"] > 19.0
    assert a["flight_time"] > 4.0
    assert a["trace"][0]["y"] == 0.0 and a["trace"][-1]["y"] <= 0.0


def test_navigation_solve_finds_shortest_path_and_reports_unreachable():
    grid = [
        "S..#....",
        ".#.#.##.",
        ".#....#.",
        ".#.##.#.",
        "...#...#",
        "##.#.#.#",
        "...#...#",
        "........",
    ]
    result = solve_navigation(grid, (0, 0), (7, 7))
    assert result["found"] is True
    assert result["path"][0] == [0, 0] and result["path"][-1] == [7, 7]
    assert result["cost"] == len(result["path"]) - 1
    for (r0, c0), (r1, c1) in zip(result["path"], result["path"][1:]):
        assert abs(r0 - r1) + abs(c0 - c1) == 1
        assert grid[r1][c1] != "#"
    blocked = solve_navigation(["S#G", "###"], (0, 0), (0, 2))
    assert blocked["found"] is False and blocked["path"] == [] and blocked["cost"] is None


def test_navigation_rejects_malformed_grids():
    for args in (["S.G", "#"], (0, 0), (0, 2)), (["S#G"], (0, 0), (0, 1)):
        try:
            solve_navigation(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError")
