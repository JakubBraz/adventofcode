from inputs import inp03


def part1(inp):
    result = 0
    for k in range(len(inp)):
        for i in range(len(inp[k])):
            if inp[k][i] == '#':
                for j in range(i + 1, len(inp[k])):
                    if inp[k][j] == '#':
                        dist = j - i
                        if k + dist < len(inp) and inp[k + dist][i] == '#' and inp[k + dist][j] == '#':
                            result += 1
    return result


def square_distance(p1, p2):
    return (p1[0] - p2[0]) * (p1[0] - p2[0]) + (p1[1] - p2[1]) * (p1[1] - p2[1])


def part2(inp):
    result = set()
    squares = [(x, y) for x in range(len(inp)) for y in range(len(inp[x])) if inp[x][y] == '#']
    s = set(squares)
    for i in range(len(squares)):
        for j in range(i + 1, len(squares)):
            x1, y1 = squares[i]
            x2, y2 = squares[j]
            dx = abs(x1 - x2)
            dy = abs(y1 - y2)
            sides = sorted([(x1, y1), (x2, y2), (x1 + dy, y1 + dx), (x2 + dy, y2 + dx)])
            if (((x1 + dy, y1 + dx) in s) and ((x2 + dy, y2 + dx) in s) and
                    square_distance(sides[0], sides[1]) * 2 == square_distance(sides[0], sides[3])):
                result.add(tuple(sides))
    return len(result)


def parse_input(inp):
    inp = inp.strip()
    inp = inp.split("\n")
    return inp


if __name__ == "__main__":
    # my_input = parse_input(inp03.test_input)
    my_input = parse_input(inp03.raw_input)
    print(part1(my_input))
    print(part2(my_input))
