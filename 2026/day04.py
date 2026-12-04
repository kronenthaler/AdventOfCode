from jupyter_core.troubleshoot import subs

from utils import *

# f = open('data/day04-sample.txt', 'r')
f = open('data/day04-final.txt', 'r')

lines = [l.strip() for l in f]

def compare(a, b):
    for i in range(0, len(a)):
        if a[i] == '?' and b[i] != '?':
            a[i] = b[i]
            continue
        if a[i] != '?' and b[i] == '?':
            continue
        if a[i] != b[i]:
            return False
    return True


def verify(window, code):
    new_length = len(window) * int(math.ceil(len(code) / len(window)))
    expanded = code + "?" * (new_length - len(code) + 1)
    for i in range(0, new_length, len(window)):
        subwindow = expanded[i: i + len(window)]
        if not compare(window, subwindow):
            break
    else:
        return True
    return False


def part1(l):
    total = 0
    for barcode in l:
        for i in range(1, len(barcode)+1):
            window = barcode[0:i]
            if verify(list(window), barcode):
                total += len(window)
                break

    return total


def part2(l):
    return part1(["".join(l)])


print("part1: ", part1(lines))
print("part2: ", part2(lines))
