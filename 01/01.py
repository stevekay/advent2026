#!/usr/bin/python3

a = {}

for b in open(0).readlines():
	c = b.strip()
	if c in a:
		a[c] += 1
	else:
		a[c] = 1

d = sorted(a, key=a.get)

partone = int(d[-3]) * int(d[-2]) * int(d[-1])
parttwo = int(d[0]) * int(d[1]) * int(d[2])

print(partone,parttwo)
