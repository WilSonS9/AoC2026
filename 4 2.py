with open('inp.txt', 'r') as f:
    l = list(''.join(f.read().split('\n')))

def tryNPattern(n, s):
    pattern = ['?'] * n # every color is unknown

    for (i, c) in enumerate(s):
        pattern_i = i % n
        pattern_c = pattern[pattern_i]
        if c == '?': # pattern[pattern_i] = c adds no constraint
            continue
        if pattern_c == '?': # pattern[pattern_i] = c adds a new constraint
            pattern[pattern_i] = c
        elif not pattern_c == c: # pattern[pattern_i] = c contradicts a previous constraint, pattern length n not possible
            return False

    return True

n    = 1
cont = True
while cont:
    print(f'Trying n={n}:')
    cont = not tryNPattern(n, l)
    if cont:
        print(f'    Not possible')
        n += 1
    else:
        print(f'    Possible!')
print(n)