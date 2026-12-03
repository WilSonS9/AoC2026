with open('inp.txt', 'r') as f:
    l = list(map(lambda s: list(s), f.read().split('\n')))

h = len(l)
w = len(l[0])

M = {(i, j): l[i][j] for i in range(h) for j in range(w)}

# get number of squares with (i, j) as the top left corner, given that (i, j) is a #
def getNSquares(i, j):
    nSquares = 0
    # search for possible top right corner
    for k in range(j + 1, w):
        c = M[(i, k)]
        if c == '#':
            sideLength = k - j
            # check if (i + sideLength, j) and (i + sideLength, j + sideLength) also are #
            bl = (i + sideLength, j)
            br = (i + sideLength, j + sideLength)
            if bl in M and M[bl] == '#' and br in M and M[br] == '#':
                nSquares += 1
    return nSquares

nSquaresTotal = 0
for i in range(h - 1): # no need to search bottom row for a top left corner
    for j in range(w - 1): # no need to search rightmost column for a top left corner
        if M[(i, j)] == '#':
            nSquaresTotal += getNSquares(i, j)

print(nSquaresTotal)