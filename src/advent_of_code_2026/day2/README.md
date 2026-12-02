# Part 2

example: rybryb
WAYPOINTS = ['r', 'o', 'y', 'g', 'b', 'v']

step 1
rybryb
^

r

available: y, b, r, y, b = y, b, r
distances: 2, 4, 6, 2, 4 = 2, 4, 6
picked: r=6
we do a swap here and go to the next step: rybryb -> rrbyyb (y<->r)

step 2
rrbyyb
 ^

r

available: b, y, y, b = y, b
distances: 4, 2, 2, 4 = 2, 4
picked: b=4
swapped: rrbyyb -> rrbyyb (b<->b)
	(which means swapping nothing because b is already in the good place)

step 3
rrbyyb
  ^

available: y, y, b = y, b 
distances: 4, 4, 6 = 4, 6 
picked: b=6
swap: rrbyyb -> rrbbyy (y<->b)

step 4
rrbbyy
   ^

available: y, y = y
distances: 4, 4 = 4
picked: y=4
swap: rrbbyy -> rrbbyy (y<->y)


step 5
rrbbyy
    ^

available: y
distances: 6
picked: y=6
swap: rrbbyy -> rrbbyy (y<->y)
