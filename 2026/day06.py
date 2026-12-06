import heapq
import math
from collections import defaultdict

from inputs import inp06


def parse_input(inp):
    inp = inp.strip().split("\n")
    result = []
    for line in inp:
        left, right = line.split("-")
        right = right.split(',')
        left = int(left)
        right = [int(x) for x in right]
        result.append([left] + right)
    return result


def dijkstra(graph, node):
    dist = defaultdict(lambda: math.inf)
    dist[node] = 0
    q = [(0, node)]
    while q:
        d, n = heapq.heappop(q)
        for neigh in graph[n]:
            if dist[neigh] > d + 1:
                dist[neigh] = d + 1
                heapq.heappush(q, (dist[neigh], neigh))
    return dist


def middle_distance(graph, node):
    d = dijkstra(graph, node)
    middle = max(d.values()) // 2
    d = {k for k, v in d.items() if v == middle}
    return d


def build_graph(inp):
    g = defaultdict(set)
    for line in inp:
        for y in line[1:]:
            g[line[0]].add(y)
            g[y].add(line[0])
    return g


def part1(inp):
    g = build_graph(inp)
    corners = [k for k in g if len(g[k]) == 2]
    corners = [middle_distance(g, x) for x in corners]
    middle_node = corners[0] & corners[1] & corners[2] & corners[3]
    return list(middle_node)[0]


def make_border(g, fst, snd, corners, i, coords):
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    x, y = i, i
    i = 0
    coords[fst] = (x, y)
    root = fst
    result = [fst, snd]
    while snd != root:
        x += directions[i][0]
        y += directions[i][1]
        if snd in coords:
            raise "unreacahble!"
        coords[snd] = (x, y)
        new_snd = min(g[snd] - {fst}, key=lambda x: len(g[x]))
        fst = snd
        snd = new_snd
        result.append(snd)
        if fst in corners:
            i += 1
    return result[:-1]


def next_level(g, old_corner, fst, snd, thd):
    result = [k for k in g if fst in g[k] and snd in g[k] and k != old_corner]
    new_corner = result[0]
    direction_node = [x for x in g[new_corner] - {fst, snd} if thd in g[x]]
    if len(direction_node) > 1:
        raise "Unreachable!"
    return new_corner, direction_node[0]


def part2(inp):
    graph = build_graph(inp)
    corners = [k for k in graph if len(graph[k]) == 2]
    corner_direction = [
        (corners[0], list(graph[corners[0]])[0]),
        (corners[0], list(graph[corners[0]])[1]),
        (corners[1], list(graph[corners[1]])[0]),
        (corners[1], list(graph[corners[1]])[1]),
        (corners[2], list(graph[corners[2]])[0]),
        (corners[2], list(graph[corners[2]])[1]),
        (corners[3], list(graph[corners[3]])[0]),
        (corners[3], list(graph[corners[3]])[1]),
    ]
    for corner, direction in corner_direction:
        g = graph.copy()
        corners = [k for k in g if len(graph[k]) == 2]
        done = set()
        coords = {corner: (0, 0)}
        border = [0] * 10
        i = 0
        while len(border) > 8:
            border = make_border(g, corner, direction, corners, i, coords)
            done.update(border)
            corner, direction = next_level(g, corner, border[1], border[-1], border[2])
            g = {k: {x for x in v if x not in done} for k, v in g.items() if k not in done}
            corners = [k for k in g if len(g[k]) == 2]
            i += 1
        if coords[1][0] - 47 == coords[2][0] - 29 == coords[3][0] - 56 and coords[1][1] - 30 == coords[2][1] - 59 == \
                coords[3][1] - 35:
            x_diff = coords[1][0] - 47
            y_diff = coords[3][1] - 35
            return f"{coords[2026][0] - x_diff},{coords[2026][1] - y_diff}"


if __name__ == "__main__":
    # day_input = parse_input(inp06.test_input)
    day_input = parse_input(inp06.raw_input)
    print(part1(day_input))
    print(part2(day_input))
