from functools import reduce

with open('inp.txt', 'r') as f:
    s = f.read()

pattern = 'roygbv'
indices = {pattern[i]: i for i in range(len(pattern))}
n_left  = {c: 0 for c in pattern}
for c in s:
    n_left[c] += 1

def furthest(c):
    i        = indices[c]
    closest  = [(pattern[(i + j) % 6], j) for j in range(1, 7)]
    furthest = closest[::-1]
    return furthest

char_order = {pattern[i]: furthest(pattern[i]) for i in range(len(pattern))}

def step(cur_c, cur_dist):
    order    = char_order[cur_c]
    new_c    = cur_c
    new_dist = cur_dist
    for (c, dist) in order:
        if n_left[c] > 0:
            n_left[c] -= 1
            new_c      = c
            new_dist  += dist
            return (new_c, new_dist)

cur_c    = 'r'
cur_dist = 0
for _ in range(len(s)):
    cur_c, cur_dist = step(cur_c, cur_dist)

print(cur_dist)