from advent_of_code_2026.day3.part1 import solve


def test_solve():
    input = """
#...#
.....
.....
.....
#...#
"""
    assert solve(input) == 1

    input = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
    assert solve(input) == 1

    input = """
#..#
.##.
.##.
#..#
"""
    assert solve(input) == 2

    input = """
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
"""
    assert solve(input) == 2

    input = """
#.#.#
.....
#.#.#
.....
#.#.#
"""

    assert solve(input) == 5

    input = """
#####
#####
#####
#####
#####
"""

    assert solve(input) == 30
