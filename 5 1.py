from collections import deque

with open('inp.txt', 'r') as f:
    l = f.read().split(' ')

def append(cur, n):
    if cur == 0:
        return n
    else:
        return int(str(cur) + str(n))

def mult(cur, n):
    return cur * n

def div(cur, n):
    return cur // n

def replace(cur, A, B):
    return int(str(cur).replace(str(A), str(B)))

def toOct(cur):
    return int(oct(cur)[2:])

def bksp(cur):
    if len(str(cur)) == 1:
        return 0
    else:
        return int(str(cur)[:-1])

btns = []

for s in l:
    op = append
    d1 = None
    d2 = None
    for c in s[1:-1]:
        if c == '*':
            op = mult
        elif c == '/':
            op = div
        elif c == '-':
            op = replace
        elif c == 'o':
            op = toOct
        elif c == 'b':
            op = bksp
        elif c.isdigit():
            d = int(c)
            if d1 is None:
                d1 = d
            elif d2 is None:
                d2 = d

    if d1 is None:
        btns.append(lambda cur, op=op: op(cur))
    elif d2 is None:
        btns.append(lambda cur, op=op, d1=d1: op(cur, d1))
    else:
        btns.append(lambda cur, op=op, d1=d1, d2=d2: op(cur, d1, d2))

states = set()
states.add(0)
q      = deque()
q.append((0, 0))

while len(q) > 0:
    cur, n_presses = q.popleft()
    for btn in btns:
        new = btn(cur)
        states.add(new)
        if n_presses < 2:
            q.append((new, n_presses + 1))

s = sum(states)
print(s)