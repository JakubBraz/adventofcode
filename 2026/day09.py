from collections import defaultdict

from inputs import inp09


def parse_input(inp):
    inp = inp.strip().split('\n')
    result = defaultdict(lambda: "x")
    x, y = 0, 0
    for i in range(len(inp)):
        x = i
        for j in range(len(inp[i])):
            result[(i, j)] = inp[i][j]
            y = j
    return result, x + 1, y + 1


def guess_elements(inp, i, j):
    change = True
    while change:
        change = False
        for x in range(i):
            for y in range(j):
                if inp[(x, y)] == '.':

                    insert = '.'
                    if inp[(x - 1, y)] in '|F7' and inp[(x + 1, y)] in '|LJ':
                        insert = '|'
                    elif inp[(x - 1, y)] in '|F7' and inp[(x, y - 1)] in '-FL':
                        insert = 'J'
                    elif inp[(x, y - 1)] in '-LF' and inp[(x, y + 1)] in '-J7':
                        insert = '-'
                    elif inp[(x, y - 1)] in '-LF' and inp[(x + 1, y)] in '|JL':
                        insert = '7'
                    elif inp[(x - 1, y)] in '|7F' and inp[(x, y + 1)] in '-J7':
                        insert = 'L'
                    elif inp[(x + 1, y)] in '|JL' and inp[(x, y + 1)] in '-J7':
                        insert = 'F'

                    if insert != '.':
                        change = True
                        inp[(x, y)] = insert
                    else:
                        can_connect = 0
                        if inp[(x - 1, y)] in '.|F7':
                            can_connect += 1
                        if inp[(x + 1, y)] in '.|JL':
                            can_connect += 1
                        if inp[(x, y - 1)] in '.-LF':
                            can_connect += 1
                        if inp[(x, y + 1)] in '.-J7':
                            can_connect += 1

                        if can_connect == 2:
                            if inp[(x - 1, y)] in '.|F7' and inp[(x + 1, y)] in '.|LJ':
                                put = '|'
                            elif inp[(x - 1, y)] in '.|F7' and inp[(x, y - 1)] in '.-FL':
                                put = 'J'
                            elif inp[(x, y - 1)] in '.-LF' and inp[(x, y + 1)] in '.-J7':
                                put = '-'
                            elif inp[(x, y - 1)] in '.-LF' and inp[(x + 1, y)] in '.|JL':
                                put = '7'
                            elif inp[(x - 1, y)] in '.|7F' and inp[(x, y + 1)] in '.-J7':
                                put = 'L'
                            elif inp[(x + 1, y)] in '.|JL' and inp[(x, y + 1)] in '.-J7':
                                put = 'F'
                            else:
                                print(x, y, inp[(x, y)], 'can_connect', can_connect)
                                raise Exception("unreachable")
                            inp[(x, y)] = put
                            change = True
    return inp


def count_print(board, i, j):
    print_time = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    result = 0
    for x in range(i):
        for y in range(j):
            if board[(x, y)] in '|-F7LJ':
                factor = (1 + y * 1000 + x)
                result += factor * print_time[board[(x, y)]]
    return result


def part1(inp):
    board, i, j = inp
    board = guess_elements(board, i, j)
    return count_print(board, i, j)


def can_insert(inp, val, x, y):
    return (val == '|' and inp[(x - 1, y)] in '.|F7' and inp[(x + 1, y)] in '.|JL' and inp[(x, y - 1)] not in '-LF' and
            inp[(x, y + 1)] not in '-J7' or
            val == 'J' and inp[(x - 1, y)] in '.|F7' and inp[(x, y - 1)] in '.-LF' and inp[(x, y + 1)] not in '-J7' and
            inp[(x + 1, y)] not in '|JL' or
            val == '-' and inp[(x, y - 1)] in '.-LF' and inp[(x, y + 1)] in '.-J7' and inp[(x - 1, y)] not in '|F7' and
            inp[(x + 1, y)] not in '|JL' or
            val == '7' and inp[(x, y - 1)] in '.-LF' and inp[(x + 1, y)] in '.|JL' and inp[(x - 1, y)] not in '|F7' and
            inp[(x, y + 1)] not in '-J7' or
            val == 'L' and inp[(x - 1, y)] in '.|F7' and inp[(x, y + 1)] in '.-J7' and inp[(x + 1, y)] not in '|JL' and
            inp[(x, y - 1)] not in '-LF' or
            val == 'F' and inp[(x + 1, y)] in '.|JL' and inp[(x, y + 1)] in '.-J7' and inp[(x - 1, y)] not in '|F7' and
            inp[(x, y - 1)] not in '-LF')


def visitable(dx, dy, c1, c2):
    return (
            c1 == '-' and (dx, dy) == (0, -1) and c2 in '-LF' or
            c1 == '-' and (dx, dy) == (0, 1) and c2 in '-J7' or
            c1 == '|' and (dx, dy) == (-1, 0) and c2 in '|F7' or
            c1 == '|' and (dx, dy) == (1, 0) and c2 in '|JL' or
            c1 == 'F' and (dx, dy) == (1, 0) and c2 in '|JL' or
            c1 == 'F' and (dx, dy) == (0, 1) and c2 in '-J7' or
            c1 == 'J' and (dx, dy) == (-1, 0) and c2 in '|F7' or
            c1 == 'J' and (dx, dy) == (0, -1) and c2 in '-LF' or
            c1 == 'L' and (dx, dy) == (-1, 0) and c2 in '|F7' or
            c1 == 'L' and (dx, dy) == (0, 1) and c2 in '-J7' or
            c1 == '7' and (dx, dy) == (1, 0) and c2 in '|JL' or
            c1 == '7' and (dx, dy) == (0, -1) and c2 in '-LF'
    )


def visit(x, y, board, visited):
    if (x, y) in visited:
        return
    visited.add((x, y))
    for i, j in [(x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)]:
        if board[(i, j)] == '.' and (i, j) not in visited:
            visit(i, j, board, visited)


def get_islands(board, i, j):
    done = set()
    result = []
    for x in range(i):
        for y in range(j):
            if board[(x, y)] == '.' and (x, y) not in done:
                new_set = set()
                visit(x, y, board, new_set)
                if new_set:
                    result.append(list(new_set))
                    done.update(new_set)
    return result


def draw(arg):
    print()
    i_max = max(x[0] for x in arg.keys() if arg[x] != 'x')
    j_max = max(x[1] for x in arg.keys() if arg[x] != 'x')
    for i in range(i_max + 1):
        line = ""
        for j in range(j_max + 1):
            line += (str(arg[(i, j)]) if (i, j) in arg else '.')
        print(line)
    print()


def step_dx(c):
    if c == '-':
        return [(0, -1), (0, 1)]
    if c == '|':
        return [(-1, 0), (1, 0)]
    if c == 'F':
        return [(1, 0), (0, 1)]
    if c == 'J':
        return [(-1, 0), (0, -1)]
    if c == 'L':
        return [(-1, 0), (0, 1)]
    if c == '7':
        return [(1, 0), (0, -1)]


def visit_point(board, x, y):
    visited = {(x, y)}
    init_xy = x, y
    touched_empty = False
    for dx, dy in step_dx(board[(x, y)]):
        prev = init_xy
        x = init_xy[0] + dx
        y = init_xy[1] + dy
        while True:
            if (x, y) in visited or board[(x, y)] == '.':
                if board[(x, y)] == '.':
                    touched_empty = True
                break
            visited.add((x, y))
            next_step = [(x + ddx, y + ddy) for ddx, ddy in step_dx(board[(x, y)]) if (x + ddx, y + ddy) != prev]
            if len(next_step) != 1:
                raise Exception("Unreachable")
            prev = x, y
            x, y = next_step[0]
    return visited, touched_empty


def has_small_cycle(board):
    elements = {k for k, v in board.items() if v in '-|FJL7'}
    size = len([v for v in board.values() if v in '-|FJL7.'])
    done = set()
    for x, y in elements:
        if (x, y) not in done:
            subset, empty_touched = visit_point(board, x, y)
            done.update(subset)
            if empty_touched == False and len(done) < size:
                return True
    return False


def solve_island(points, board, path):
    if not points:
        if has_small_cycle(board):
            return []
        return [path]
    x, y = points[0]
    rest = points[1:]
    result = []
    for c in '-|FJL7':
        if can_insert(board, c, x, y):
            board[(x, y)] = c
            r = solve_island(rest, board, path + [(x, y, c)])
            result = result + r
            board[(x, y)] = '.'
    return result


def apply_islands(solved_islands, board):
    if not solved_islands:
        return not has_small_cycle(board)
    arg = solved_islands[0][1]
    for candidate in arg:
        for x, y, c in candidate:
            board[(x, y)] = c
        if apply_islands(solved_islands[1:], board):
            return True
        for x, y, c in candidate:
            board[(x, y)] = '.'
    return False


def part2(inp):
    board, i, j = inp
    board = guess_elements(board, i, j)
    change = True
    while change:
        possibilities = []
        islands = get_islands(board, i, j)
        for island in islands:
            r = solve_island(island, board, [])
            possibilities.append((len(r), r))

        possibilities.sort()
        one_possibility = [x for x in possibilities if x[0] == 1]

        apply_islands(one_possibility, board)
        if len(one_possibility) == 0:
            change = False

    return count_print(board, i, j)


if __name__ == "__main__":
    # day_input = parse_input(inp09.test_input)
    day_input = parse_input(inp09.raw_input)
    print(part1(day_input))
    print(part2(day_input))
