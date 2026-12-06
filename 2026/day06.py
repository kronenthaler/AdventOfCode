from cgitb import lookup

from utils import *

# f = open('data/day06-sample.txt', 'r'); target = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
f = open('data/day06-final.txt', 'r'); target = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

lines = [l.strip() for l in f]

G = {}
for l in lines:
    links = re.match(r'(\d+)-(.*)', l)
    src = int(links[1])
    nodes = [int(x) for x in links[2].split(',')]
    G[src] = G.get(src, set()) | set(nodes)
    for n in nodes:
        G[n] = G.get(n, set()) | {src}


def part1(G):
    visited = dict()  # node = (i,j)
    corner = [n for n, v in G.items() if len(v) == 2][0]

    visited[corner] = (0, 0)
    queue = list()
    for n in G[corner]:
        queue.append((n, (0, 0)))
        break

    # builds the perimeter -> max i, max j
    incs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    current_inc = 0
    while queue:
        current, (i, j) = queue.pop()
        inc = incs[current_inc]

        if len(G[current]) == 2:
            current_inc = (current_inc + 1) % 4
        visited[current] = (i+inc[0], j+inc[1])

        for n in G[current]:
            if n not in visited and len(G[n]) < 4:
                queue.append((n, (i+inc[0], j+inc[1])))

    maxi, maxj = 0, 0
    for _, (i, j) in visited.items():
        maxi = max(maxi, i)
        maxj = max(maxj, j)

    lookup = list([list([-1 for _ in range(maxj + 1)]) for _ in range(maxi + 1)])
    for n, (i,j) in visited.items():
        lookup[i][j] = n

    [print(l) for l in lookup]

    # fill up the center per rows
    for i in range(1, maxi+1):
        for j in range(1, maxj+1):
            # position i,j -> the node that has neigbors, G[i-1][j], and G[i][j-1]
            cell = G[lookup[i-1][j]] & G[lookup[i][j-1]]
            for candidate in cell:
                if candidate not in visited:
                    visited[candidate] = (i, j)
                    lookup[i][j] = candidate
                    break
    return lookup[maxi//2][maxj//2], visited

def part2(matrix):
    def bounds(x):
        maxi, maxj = 0, 0
        for _, (i, j) in x.items():
            maxi = max(maxi, i)
            maxj = max(maxj, j)
        return maxi, maxj

    def pprint(x):
        maxi, maxj = bounds(x)
        lookup = list([list([-1 for _ in range(maxj + 1)]) for _ in range(maxi + 1)])
        for n, (i, j) in x.items():
            lookup[i][j] = n
        [print(l) for l in lookup]
        print('='*100)

    # rotate and flip until
    def rotate(x, maxi, maxj): # returns it rotated 90 cw
        result = dict()
        for id, (i, j) in x.items():
            result[id] = (j, maxi-i)
        return result

    def flip_h(x, maxi, maxj): # returns it flipped along the h
        result = dict()
        for id, (i, j) in x.items():
            result[id] = (maxi-i, j)
        return result

    def flip_v(x, maxi, maxj): # returns it flipped along the h
        result = dict()
        for id, (i, j) in x.items():
            result[id] = (i, maxj-j)
        return result

    def shift(x, di, dj): # shifts all coordinates by di, dj
        result = dict()
        for id, (i, j) in x.items():
            result[id] = (i + di, j + dj)
        return result

    def check(x):
        for id, (i, j) in target.items():
            print(id, x[id], (i, j))
            if x[id] != (i, j):
                return False
        return True

    def identity(x, maxi, maxj):
        result = dict()
        for id, (i, j) in x.items():
            result[id] = (i, j)
        return result

    maxi, maxj = bounds(matrix)

    options = [matrix]
    for i in range(4):
        options.append(rotate(options[-1], maxi, maxj))

    for i in range(len(options)):
        options.append(flip_h(options[i], maxi, maxj))
        options.append(flip_v(options[i], maxi, maxj))

    for opt in options:
        pprint(opt)
        posi, posj = opt[1]
        ti, tj = target[1]
        shifted = shift(opt, ti - posi, tj - posj)
        if check(shifted):
            pprint(shifted)
            return shifted[2026]

    return None


center, lookup = part1(G)
print("part1: ", center)
print("part2: ", part2(lookup))
