from math import prod    

with open('i1') as f:
    inp = f.read().strip()

lines = [int(x) for x in inp.split('\n')]

m = {}
for num in lines:
    if num in m:
        m[num] += 1
    else:
        m[num] = 1

s = sorted(zip(m.values(), m.keys()))

print("Part 1:", prod([x[1] for x in s[-3:]]))
print("Part 2:", prod([x[1] for x in  s[0:3]]))
