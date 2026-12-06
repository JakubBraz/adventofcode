from collections import deque

from inputs import inp05


def parse_input(inp):
    result = []
    for button in inp.strip().split():
        if "oct" in button:
            result.append((button_oct, []))
        elif "bksp" in button:
            result.append((button_bksp, []))
        elif "->" in button:
            v1 = int(button[1])
            v2 = int(button[4])
            result.append((button_repl, [v1, v2]))
        elif "*" in button:
            v3 = int(button[2:-1])
            result.append((button_aster, [v3]))
        elif "/" in button:
            v4 = int(button[2:-1])
            result.append((button_div, [v4]))
        else:
            v5 = int(button[1:-1])
            result.append((button_a, [v5]))
    return result


def button_a(val, args):
    return 10 * val + args[0]


def button_aster(val, args):
    return args[0] * val


def button_div(val, args):
    return val // args[0]


def button_repl(val, args):
    val = str(val)
    val = val.replace(str(args[0]), str(args[1]))
    return int(val)


def button_oct(val, args):
    return int(oct(val)[2:])


def button_bksp(val, args):
    return val // 10


def solve(val, level, buttons, result):
    if level >= 3:
        return
    for b, args in buttons:
        new_val = b(val, args)
        result.add(new_val)
        solve(new_val, level + 1, buttons, result)
    return


def part1(inp):
    res = {0}
    solve(0, 0, inp, res)
    return sum(res)


def part2(inp):
    q = deque([0])
    s = {0}
    while q:
        v = q.popleft()
        for b, args in inp:
            new_val = b(v, args)
            if new_val < 10000 and new_val not in s:
                s.add(new_val)
                q.append(new_val)
    return sum(s)


if __name__ == "__main__":
    # day_input = parse_input(inp05.test_input)
    day_input = parse_input(inp05.raw_input)
    print(part1(day_input))
    print(part2(day_input))
