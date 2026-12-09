from utils import *

f = open('data/day09-sample.txt', 'r')
# f = open('data/day09-final.txt', 'r')

lines = [list("#"+l.strip()+"#") for l in f]
lines.insert(0, list('#'*len(lines[0])))
lines.append(list('#'*len(lines[0])))
blocks = sum(1 for i in range(1, len(lines)-1) for j in range(1, len(lines[i])-1) if lines[i][j] == '#')

cost = { '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '#': 0, '.': 0 }
N = ['|', 'F', '7']
S = ['|', 'J', 'L']
W = ['-', 'J', '7']
E = ['-', 'F', 'L']
D = ['.']
BN = ['#', '-', 'J', 'L']
BS = ['#', '-', 'F', '7']
BE = ['#', '|', 'J', '7']
BW = ['#', '|', 'L', 'F']

def calculate_cost(c, i, j):
    return cost[c] * (1 + (i-1) + (j-1)*1000)

def deduce(i, j, board):
    neighs = neighbors(i, j, board)

    # forced by connection
    case0 = {
        '|': [{'N': N, 'S': S}],
        '-': [{'E': E, 'W': W}],
        'J': [{ 'N': N, 'E': E }],
        'L': [{ 'N': N, 'W': W }],
        '7': [{ 'S': S, 'E': E }],
        'F': [{ 'S': S, 'W': W }],
    }

    # force by blockages
    case1 = {
        '|': [{'N': D + N, 'S': D + S, 'E': BE, 'W': BW}],
        '-': [{'N': BN, 'S': BS, 'E': D + E, 'W': D + W}],
        'L': [{'N': D + N , 'S': BS, 'E': BE, 'W': D + W}],
        'J': [{'N': D + N, 'S': BS, 'E': D+E, 'W': BW}],
        '7': [{'N': BN, 'S': D + S, 'E': D+E, 'W': BW}],
        'F': [{'N': BN, 'S': D + S, 'E': BE, 'W': D+W}],
    }


    options = [case0, case1]
    for index, option in enumerate(options):
        for sol, req in option.items(): # sol, list<hashes>
            for condition in req: # conditiosn is a hash: nPos=what can be. they are AND
                for needN, values in condition.items():
                    if needN not in neighs or board[neighs[needN][0]][neighs[needN][1]] not in values:
                        break
                else:
                    # match and solution!
                    return sol

    return '.' # don't know yet


def neighbors(i, j, board):
    open = {}
    n = len(board)
    m = len(board[0])
    for (di, dj), D in Steps2DWithDirection:
        if 0 <= i + di < n and 0 <= j + dj < m:
            open[D] = (i + di, j + dj)
    return open


def part1(l):
    [print("".join(r)) for r in l]
    changes=True
    while changes:
        changes = False
        for i in range(len(l)):
            for j in range(len(l[i])):
                if l[i][j] == '.':
                    solution = deduce(i, j, l)
                    if solution != '.':
                        l[i][j] = solution
                        changes = True

    # print('dots', sum(1 for i in range(1, len(l)-1) for j in range(1, len(l[i])-1) if l[i][j] == '.'))
    [print("".join(r)) for r in l]
    cost = sum(calculate_cost(l[i][j], i, j) for i in range(1, len(l)-1) for j in range(1, len(l[i])-1))
    return cost

def valid_options(s):
    options = {
        'L': {'N': N, 'W': W},
        'F': {'W': W, 'S': S},
        '|': {'N': N, 'S': S},
        'J': {'N': N, 'E': E},
        '7': {'S': S, 'E': E},
        '-': {'E': E, 'W': W},
        '.': {},
        '#': {}
    }
    return options[s]


def is_solution(board, blocks):
    visited = set()
    start = (1, 1)
    queue = [start]
    visited.add(start)
    last = start
    while queue:
        i, j = queue.pop()
        last = (i, j)
        s = board[i][j]
        neighs = neighbors(i, j, board)
        options = valid_options(s)
        for D, (ni, nj) in neighs.items():
            if D in options and board[ni][nj] in options[D] and (ni, nj) not in visited:
                queue.append((ni, nj))
                visited.add((ni, nj))

    # does it close a loop!
    close_loop = False
    i, j = last
    neighs = neighbors(i, j, board)
    options = valid_options(board[i][j])
    for D, (ni, nj) in neighs.items():
        if D in options and board[ni][nj] in options[D] and (ni, nj) == start:
            close_loop = True

    return close_loop and len(visited) + blocks == (len(board)-2)*(len(board[0])-2)

def valid_pairs(i,j,board):
    candidates = set()
    neighs = neighbors(i, j, board)
    # for D, (ni, nj) in neighs.items():
    #     if D == 'N' and board[ni][nj] in N:
    #         candidates = candidates | set(S)
    #     if D == 'S' and board[ni][nj] in S:
    #         candidates = candidates | set(N)
    #     if D == 'E' and board[ni][nj] in E:
    #         candidates = candidates | set(W)
    #     if D == 'W' and board[ni][nj] in W:
    #         candidates = candidates | set(E)

    # forced by connection
    case0 = {
        '|': [{'N': N, 'S': S}],
        '-': [{'E': E, 'W': W}],
        'J': [{'N': N, 'E': E}],
        'L': [{'N': N, 'W': W}],
        '7': [{'S': S, 'E': E}],
        'F': [{'S': S, 'W': W}],
    }

    # force by blockages
    case1 = {
        '|': [{'N': D + N, 'S': D + S}],
        '-': [{'E': D + E, 'W': D + W}],
        'L': [{'N': D + N, 'W': D + W}],
        'J': [{'N': D + N, 'E': D + E}],
        '7': [{'S': D + S, 'E': D + E}],
        'F': [{'S': D + S, 'W': D + W}],
    }

    options = [case0, case1]
    for index, option in enumerate(options):
        for sol, req in option.items():  # sol, list<hashes>
            for condition in req:  # conditiosn is a hash: nPos=what can be. they are AND
                for needN, values in condition.items():
                    if needN not in neighs or board[neighs[needN][0]][neighs[needN][1]] not in values:
                        break
                else:
                    # match and solution!
                    candidates.add(sol)
    print(candidates)
    return candidates


def bt(dots, board):
    # print(len(dots))
    if len(dots) == 0:
        # print('testing solution')
        return is_solution(board, blocks)

    i, j = dots.pop(0)
    pairs = valid_pairs(i, j, board)
    for option in pairs:
        board[i][j] = option
        if bt(dots, board):
            return True
        board[i][j] = '.'

    dots.append((i, j))
    return False


def part2(l):
    print(is_solution(l, blocks))
    dots = list([(i, j) for i in range(1, len(l) - 1) for j in range(1, len(l[i]) - 1) if l[i][j] == '.'])
    if bt(dots, l):
        cost = sum(calculate_cost(l[i][j], i, j) for i in range(1, len(l) - 1) for j in range(1, len(l[i]) - 1))
        return cost
    else:
        return -666


print("part1: ", part1(lines))
print("part2: ", part2(lines)) # inspiration: https://github.com/morgoth1145/advent-of-code/blob/7bb4a3031df427c9365e2351c264c4eef113212e/2026/09/solution.py
