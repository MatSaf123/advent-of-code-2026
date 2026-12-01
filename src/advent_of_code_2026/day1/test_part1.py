from advent_of_code_2026.day1.part1 import solve


def test_solve():
    data = [
        57,
        57,
        55,
        57,
        76,
        78,
        57,
        45,
        43,
        78,
        43,
        76,
        43,
        78,
        57,
        45,
        57,
        76,
        43,
        43,
        76,
    ]

    assert solve(data) == 186276
