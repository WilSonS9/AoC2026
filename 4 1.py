from collections import deque

with open('inp.txt', 'r') as f:
    l = list(map(lambda s: list(s), f.read().split('\n')))

colors = 'roygbv'

def tryPattern(pattern, s):
    n = len(pattern)
    for (i, c) in enumerate(s):
        pattern_c = pattern[i % n]
        if c == '?' or c == pattern_c:
            continue
        else:
            return False
    return True

def getMinLen(s):
    bases = deque()
    bases.appendleft('')
    while True:
        base = bases.popleft()
        for c in colors:
            pattern = base + c
            if tryPattern(pattern, s):
                return len(pattern)
            bases.append(pattern)

n = 0
for s in l:
    n += getMinLen(s)

print(n)