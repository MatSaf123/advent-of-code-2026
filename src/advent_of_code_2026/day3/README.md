# Part 1

A map

#...#
.....
.....
.....
#...#

equal to boolean

10001
00000
00000
00000
10001

We see a single square here, with a = 3. Coords of corners:
0,0; 0,4; 4,0; 4,4

How do we know this is a square?:
1. In a row, identify all pairs of points
2. Iterate over the pairs
3. For each pair, earn `a` between the corners
4. For each corner in the pair, go `a` down - if both points find matching corners, we have a square


10101 // 0,0; 2,0; 4,0 => (0,0;2,0) (0,0;4,0) (2,0;4,0)
00000
00000
00000
10101

# Part 2

TODO