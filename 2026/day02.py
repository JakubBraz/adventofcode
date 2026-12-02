from collections import Counter

from inputs import inp02

def parse_input(inp):
    inp = inp.strip()
    return inp

def part1(inp):
    dists = {
        "ro": 1, "ry": 2, "rg": 3, "rb": 4, "rv": 5, "rr": 6,
        "oy": 1, "og": 2, "ob": 3, "ov": 4, "or": 5, "oo": 6,
        "yg": 1, "yb": 2, "yv": 3, "yr": 4, "yo": 5, "yy": 6,
        "gb": 1, "gv": 2, "gr": 3, "go": 4, "gy": 5, "gg": 6,
        "bv": 1, "br": 2, "bo": 3, "by": 4, "bg": 5, "bb": 6,
        "vr": 1, "vo": 2, "vy": 3, "vg": 4, "vb": 5, "vv": 6,
    }
    current = "r"
    result = 0
    for c in inp:
        d = dists[f'{current}{c}']
        result += d
        current = c
    return result

def part2(inp):
    c = Counter(inp)
    inp = 'r' * c['r'] + 'v' * c['v'] + 'b' * c['b'] + 'g' * c['g'] + 'y' * c['y'] + 'o' * c['o']
    return part1(inp)

if __name__ == "__main__":
    inp = parse_input(inp02.raw_input)
    # inp = parse_input(inp02.test_input)
    print(part1(inp))
    print(part2(inp))
