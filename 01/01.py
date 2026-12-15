#!/usr/bin/python3
import fileinput

a = {}

for b in open(0).readlines():
	c = b.strip()
	if c in a:
		a[c] += 1
	else:
		a[c] = 1

v = int(sorted(a, key=a.get, reverse=True)[0]) * \
    int(sorted(a, key=a.get, reverse=True)[1]) * \
    int(sorted(a, key=a.get, reverse=True)[2])
print(v)

v = int(sorted(a, key=a.get)[0]) * \
    int(sorted(a, key=a.get)[1]) * \
    int(sorted(a, key=a.get)[2])
print(v)
