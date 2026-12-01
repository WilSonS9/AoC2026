from collections import defaultdict
from functools import reduce
from math import prod

with open('inp.txt', 'r') as f:
    l = list(map(int, f.read().split('\n')))

uniques = set(l)

def f(ids, n):
    ids[n] += 1
    return ids

freqs = reduce(f, l, defaultdict(int))
nFreqs = [(n, freqs[n]) for n in uniques]
nFreqs.sort(key=lambda p: p[1], reverse=True)

bots = [n for (n, f) in nFreqs[-3:]]

ans = prod(bots)

print(ans)