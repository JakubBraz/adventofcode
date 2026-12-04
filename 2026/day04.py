from inputs import inp04


def parse_input(inp):
    inp = inp.strip().split('\n')
    return inp


def cycles(cycle_len, target):
    for i in range(cycle_len):
        s = set()
        j = i
        while j < len(target):
            s.add(target[j])
            j += cycle_len
        if "?" in s and len(s) > 2 or "?" not in s and len(s) > 1:
            return False
    return True


def min_cycle(target):
    for i in range(1, len(target) + 1):
        if cycles(i, target):
            return i


def part1(inp):
    return sum(min_cycle(target) for target in inp)


def part2(inp):
    return min_cycle(''.join(inp))


if __name__ == "__main__":
    # day_input = parse_input(inp04.test_input)
    day_input = parse_input(inp04.raw_input)
    print(part1(day_input))
    print(part2(day_input))
