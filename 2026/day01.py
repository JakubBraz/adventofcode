from collections import Counter

from inputs import inp01


def part1(inp):
    result = inp.most_common(3)
    return result[0][0] * result[1][0] * result[2][0]


def part2(inp):
    result = sorted([(x, y) for x, y in inp.items()], key=lambda x: x[1])
    return result[0][0] * result[1][0] * result[2][0]


def parse_input(inp):
    inp = inp.strip()
    inp = Counter([int(x) for x in inp.split("\n")])
    return inp


if __name__ == "__main__":
    # parsed = parse_input(inp01.test_input)
    parsed = parse_input(inp01.raw_input)
    print(part1(parsed))
    print(part2(parsed))
