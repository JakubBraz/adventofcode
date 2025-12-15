"""
My score:
part 1: 10     306   1698  **
"""
import math
import multiprocessing
from collections import deque

import sympy
import sympy.solvers

from inputs import inp10


def parse_input(inp):
    result = []
    for line in inp.split("\n"):
        left_square = line.find("[")
        right_square = line.find("]")
        left_bracket = line.find("{")
        right_bracket = line.find("}")
        lights = [x for x in line[left_square + 1:right_square]]
        buttons = [[int("".join(z for z in y if z.isdigit())) for y in x.split(",")] for x in
                   line[right_square + 2:left_bracket - 1].split(" ")]
        joltage = [int(x) for x in line[left_bracket + 1:right_bracket].split(",")]
        result.append((lights, buttons, joltage))
    return result


def configure(buttons, lights):
    visited = set()
    q = deque([(0, lights)])
    while q:
        step, lights = q.pop()
        if all(x == "." for x in lights):
            return step
        if lights not in visited:
            visited.add(lights)
            for button_set in buttons:
                arr = [x for x in lights]
                for b in button_set:
                    arr[b] = "." if arr[b] == "#" else "#"
                q.appendleft((step + 1, "".join(arr)))


def replace_variables(max_press, level, params, conditions):
    if level == 0:
        s = 0
        for coefficients, const in conditions:
            t = sum(params[i] * coefficients[i] for i in range(len(params))) + const
            rounded = round(t)
            if t < -0.1 or abs(t - rounded) > 0.1:
                return math.inf
            s += rounded
        return s + sum(params)

    result = math.inf
    for i in range(max_press[level - 1]):
        params[level - 1] = i
        res = replace_variables(max_press, level - 1, params, conditions)
        result = min(res, result)
    return result


def choose_limit(init_res, missing_symbols_indices, symbols):
    conditions = []
    for r, ex in init_res.items():
        const_val = float(ex.subs([(symbols[m], 0) for m in missing_symbols_indices]))
        coefficients = [float(ex.coeff(symbols[m])) for m in missing_symbols_indices]
        conditions.append((coefficients, const_val))
    return conditions


def solve_eq(buttons, joltage):
    variables = [[int(i in b) for b in buttons] for i in range(len(joltage))]
    symbols = sympy.symbols(f"x:{len(buttons)}")
    eq = [[symbols[i] * variables[j][i] for i in range(len(buttons))] for j in range(len(joltage))]
    eq = [sum(eq[i]) - joltage[i] for i in range(len(joltage))]
    res = sympy.solve(eq)
    missing_symbols = [i for i, v in enumerate(symbols) if v not in res]
    unknowns = len(missing_symbols)
    max_press = [min(joltage[j] + 1 for j in buttons[i]) for i in missing_symbols]
    conditions = choose_limit(res, missing_symbols, symbols)
    return replace_variables(max_press, unknowns, [0] * unknowns, conditions)


def solve_chunk(arg):
    _, buttons, joltage = arg
    result = solve_eq(buttons, joltage)
    return result


def part1(arg):
    result = 0
    for machine in arg:
        lights, buttons, _ = machine
        result += configure(buttons, "".join(lights))
    return result


def part2(arg):
    pool = multiprocessing.Pool(8)
    result = pool.map(solve_chunk, arg)
    return sum(result)


if __name__ == "__main__":
    print(part1(parse_input(inp10.raw_input)))
    print(part2(parse_input(inp10.raw_input)))
