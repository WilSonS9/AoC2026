with open('inp.txt', 'r') as f:
    l = list(map(lambda s: list(s), f.read().split('\n')))

h = len(l)
w = len(l[0])

M = {(i, j): l[i][j] for i in range(h) for j in range(w)}

# get number of squares with (i, j) as the top left corner, given that (i, j) is a #
def getNSquares(i, j):
    nSquares = 0
    # search for possible top right corner
    for dj in range(1, w - j):
        for di in range(h - i):
            tr = (i + di, j + dj)
            c = M[tr]
            if c == '#':
                # check if bottom left and bottom right corners also are #
                bl = (i + dj, j - di)
                br = (i + di + dj, j + dj - di)
                if bl in M and M[bl] == '#' and br in M and M[br] == '#':
                    nSquares += 1
    return nSquares

nSquaresTotal = 0
for i in range(h - 1): # no need to search bottom row for a top left corner
    for j in range(w - 1): # no need to search rightmost column for a top left corner
        if M[(i, j)] == '#':
            nSquaresTotal += getNSquares(i, j)

print(nSquaresTotal)