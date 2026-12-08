from inputs import inp08


def parse_input(inp):
    inp = inp.split('\n')
    inp = [x[x.rfind(' ') + 1:] for x in inp]
    return inp[0], int(inp[1]), int(inp[2])


def step(i, val):
    return val + val[i:2 * i + 1][::-1]


def get_letter(start, i, triangles):
    while i >= len(start):
        lower = find_bound(triangles, i)
        diff = i - triangles[lower]
        prev_upper = lower * 2
        i = prev_upper - diff
    return start[i]


def get_triangles(limit, offset):
    result = [offset]
    i = 1
    while result[-1] < limit:
        result.append(result[-1] + i)
        i += 1
    return result


def find_bound(triangles, i):
    left = 0
    right = len(triangles) - 1
    result = -1
    while left <= right:
        m = (left + right) // 2
        if triangles[m] <= i:
            result = m
            left = m + 1
        else:
            right = m - 1
    return result


def part1(inp):
    val, start, size = inp
    i = 0
    while len(val) < start + size:
        val = step(i, val)
        i += 1
    return val[start - 1:start - 1 + size]


def part2(inp):
    val, start, size = inp
    start += 100_000_000_000_000
    t = get_triangles(start + size + 1, len(val))
    return ''.join(get_letter(val, i, t) for i in range(start - 1, start + size - 1))


if __name__ == "__main__":
    # day_input = parse_input(inp08.test_inpput)
    day_input = parse_input(inp08.raw_input)
    print(part1(day_input))
    print(part2(day_input))
