from functools import reduce

with open('inp.txt', 'r') as f:
    s = f.read()

pattern = 'roygbv'
indices = {pattern[i]: i for i in range(len(pattern))}

def dist(c1, c2):
    i1, i2 = indices[c1], indices[c2]
    # get distance between 1 and 6
    return (i2 - i1 - 1) % 6 + 1

def step(state, new_c):
    cur_c, cur_dist = state
    new_state       = (new_c, cur_dist + dist(cur_c, new_c))
    return new_state

def total_dist(s):
    state = ('r', 0) # (c, dist)
    final_state = reduce(step, s, state)
    total_dist  = final_state[1]
    return total_dist

print(total_dist(s))