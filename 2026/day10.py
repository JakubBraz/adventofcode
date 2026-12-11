import heapq
from collections import defaultdict
from functools import reduce

from inputs import inp10

MAX_INT = 1_000_000_000


def parse_map(inp):
    inp = inp.split('\n')
    inp = [[x for x in line] for line in inp]
    robots = []
    shelters = []
    for x in range(len(inp)):
        for y in range(len(inp[0])):
            if inp[x][y] == '@':
                inp[x][y] = '.'
                robots.append((x, y))
            elif inp[x][y] == 'S':
                inp[x][y] = '.'
                shelters.append((x, y))
    return inp, robots, shelters


def parse_input(inp):
    inp = inp.strip().split("\n\n")
    return [parse_map(x) for x in inp]


def dijkstra(board, x, y):
    dist = defaultdict(lambda: MAX_INT)
    dist[(x, y)] = 0
    q = [(0, x, y)]
    while q:
        d, x, y = heapq.heappop(q)
        for i, j in move(board, x, y):
            if d + 1 < dist[(i, j)]:
                dist[(i, j)] = d + 1
                heapq.heappush(q, (dist[(i, j)], i, j))
    return dist


def multi_dijkstra(board, pos, dist_to_dest, limit):
    dist = defaultdict(lambda: MAX_INT)
    dist[pos] = 0
    q = [(0, pos)]
    while q:
        d, pos = heapq.heappop(q)
        if not limit or all(dist_to_dest[xy] + d < limit for xy in pos):
            for new_pos in multi_move(board, pos):
                if d + 1 < dist[new_pos]:
                    dist[new_pos] = d + 1
                    heapq.heappush(q, (dist[new_pos], new_pos))
    return dist


def multi_move(board, pos):
    result = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        sub_res = []
        for x, y in pos:
            if board[x + dx][y + dy] == '.':
                sub_res.append((x + dx, y + dy))
            else:
                sub_res.append((x, y))
        result.append(tuple(sub_res))
    return result


def move(board, x, y):
    result = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if board[x + dx][y + dy] == '.':
            result.append((x + dx, y + dy))
    return result


def solve_multi_map(arg, limit):
    board, robots, shelters = arg
    pos = tuple(robots)
    distances = get_distance_to_shelter(board, shelters)
    dist = multi_dijkstra(board, pos, distances, limit)
    return dist[tuple(shelters)]


def solve_map(arg):
    board, robots, shelters = arg
    result = 0
    for x, y in robots:
        dist = dijkstra(board, x, y)
        for sx, sy in shelters:
            if dist[(sx, sy)] < MAX_INT:
                result += dist[(sx, sy)]
    return result


def get_distance_to_shelter(board, shelters):
    result = {}
    for x, y in shelters:
        dist = dijkstra(board, x, y)
        for (x, y), d in dist.items():
            result[(x, y)] = d
    return result


def part1(arg):
    return reduce(lambda acc, val: acc * val, [solve_map(x) for x in arg], 1)


def part2(arg):
    result = 1
    # limits found manually by running the simulation
    limits = [None, 30, 35, 80, None]
    for i in range(len(arg)):
        r = solve_multi_map(arg[i], limits[i])
        result *= r
    return result


def draw(board, robots, shelters):
    result = [[x for x in row] for row in board]
    for x, y in shelters:
        result[x][y] = "S"
    for x, y in robots:
        result[x][y] = "@"
    for line in result:
        print(''.join(line))
    print()


def move_robots(board, robots, d):
    for i in range(len(robots)):
        if board[robots[i][0] + d[0]][robots[i][1] + d[1]] == '.':
            robots[i][0] += d[0]
            robots[i][1] += d[1]


def simulation(arg):
    board, robots, shelters = arg
    for x, y in shelters:
        board[x][y] = '.'
    for x, y in robots:
        board[x][y] = '.'
    robots = [[x[0], x[1]] for x in robots]
    init_robots = [[x[0], x[1]] for x in robots]
    step = 0
    while True:
        print(step)
        draw(board, robots, shelters)
        inp = input()
        if inp == "a":
            move_robots(board, robots, [0, -1])
        elif inp == "d":
            move_robots(board, robots, [0, 1])
        elif inp == "w":
            move_robots(board, robots, [-1, 0])
        elif inp == "s":
            move_robots(board, robots, [1, 0])
        elif inp in "er":
            robots = init_robots
            step = 0
        if inp in "wsad":
            step += 1


if __name__ == "__main__":
    # print(part1(parse_input(inp10.test_input)))
    print(part1(parse_input(inp10.raw_input)))
    print(part2(parse_input(inp10.raw_input)))
    # simulation(parse_input(inp10.raw_input)[4])
