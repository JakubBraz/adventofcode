from collections import defaultdict

from inputs import inp07

import sympy


def parse_input(inp):
    inp = inp.strip().split("\n")
    result = defaultdict(list)
    for line in inp:
        space = line.find(' ')
        k = line[:space]
        rest = line[space + 1:]
        if "is at" in rest:
            x = rest[6:].split(',')
            result[k].append((int(x[0]), int(x[1])))
        elif "between" in rest:
            x = rest[11:].split(' and ')
            result[k].append(("between", x[0], x[1]))
        elif "from" in rest:
            i = rest.find("from")
            target = rest[i + 5:]
            rest = ''.join(x for x in rest if x == ',' or x.isdigit() or x == '+' or x == '-').split(',')
            result[k].append(('from', int(rest[0]), int(rest[1]), target))
        else:
            raise Exception("unreachable")
    return result


def position(node, inp, memo):
    if node in memo:
        return memo[node]
    if len(inp[node]) == 0:
        print(node)
    g = inp[node][0]
    if len(g) == 2:
        return g
    if g[0] == "from":
        x, y = g[1], g[2]
        n = g[3]
        result = position(n, inp, memo)
        memo[node] = (result[0] + x, result[1] + y)
        return memo[node]
    if g[0] == 'between':
        n1, n2 = g[1], g[2]
        n1 = position(n1, inp, memo)
        n2 = position(n2, inp, memo)
        memo[node] = ((n1[0] + n2[0]) // 2, (n1[1] + n2[1]) // 2)
        return memo[node]


def part1(inp):
    result = position("SHOVEL", inp, {})
    return f"{result[0]},{result[1]}"


def part2(inp):
    return f"{solve_eq(inp, 'x', 0)},{solve_eq(inp, 'y', 1)}"


def solve_eq(inp, suffix, index):
    s = {}
    for line in inp07.raw_input.split('\n'):
        for word in line.split():
            if all(x.isupper() for x in word):
                s[word + suffix] = sympy.symbols(word + suffix)
    eqs = []
    for k, vals in inp.items():
        for v in vals:
            if len(v) == 2:
                eqs.append(s[k + suffix] - v[index])
            elif v[0] == 'from':
                eqs.append(s[v[3] + suffix] + v[index + 1] - s[k + suffix])
            elif v[0] == 'between':
                eqs.append(s[v[1] + suffix] + s[v[2] + suffix] - 2 * s[k + suffix])
            else:
                raise Exception("unreachable")

    i = list(s.values()).index(s['X' + suffix])
    res = sympy.linsolve(eqs, [vv for vv in s.values()])
    return list(res)[0][i]


if __name__ == "__main__":
    # day_input = parse_input(inp07.test_input)
    day_input = parse_input(inp07.raw_input)
    print(part1(day_input))
    print(part2(day_input))
