from advent_of_code_2026.day2.part2 import solve, rearrange, get_furthest_waypoint_idx


def test_get_furthest_waypoint():
    assert get_furthest_waypoint_idx("r", "ybryb", 0) == 2
    assert get_furthest_waypoint_idx("y", "ybryb", 0) == 0
    assert get_furthest_waypoint_idx("b", "ybryb", 0) == 1
    assert get_furthest_waypoint_idx("r", "ybyb", 0) == 1
    assert get_furthest_waypoint_idx("r", "yyyb", 0) == 3

    assert get_furthest_waypoint_idx("r", "rybryb", 1) == 3
    assert get_furthest_waypoint_idx("r", "rryyyb", 2) == 5
    assert get_furthest_waypoint_idx("y", "rybryb", 2) == 4


def test_rearrange_program():
    assert rearrange("rybryb") == ("rrbbyy")
    assert rearrange("vrvbvg") == ("rvvvbg")


def test_solve():
    assert solve("rybryb") == 32
    assert solve("vrvbvg") == 33
    assert solve("groovyyoyo") == 55
    assert solve("roygbvroygbvroygbv") == 103
