from advent_of_code_2026.day2.part1 import solve


def test_solve():
    assert solve("obbvb") == 16
    assert solve("roygbv") == 11 
    assert solve("vbgyor") == 30 
    assert solve("vvvvvv") == 35 