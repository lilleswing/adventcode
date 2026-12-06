import sys
from collections import deque
import re
import datetime
from typing import Callable, Any

DAY = "05"


class Game(object):
    def __init__(self, starting_val: str, moves: list[Callable]):
        self.moves = moves
        self.starting_val = starting_val

    def make_move(self):
        retval = []
        for m in self.moves:
            v = m(self.starting_val)
            if len(v) > 4:
                retval.append(self.starting_val)
            else:
                retval.append(v)
        return set(retval)


class Append:
    def __init__(self, a):
        self.a = a

    def __call__(self, s):
        return str(int(s) * 10 + int(self.a))

    def __repr__(self):
        return f"[{self.a}]"


class Divide:
    def __init__(self, a):
        self.a = a

    def __call__(self, s) -> str:
        return str(int(s) // int(self.a))

    def __repr__(self):
        return f"[/{self.a}]"


class Multiply:
    def __init__(self, a):
        self.a = a

    def __call__(self, s):
        return str(int(s) * int(self.a))

    def __repr__(self):
        return f"[*{self.a}]"


class Replace:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def __call__(self, s):
        s_new = s.replace(self.a, self.b, -1)
        return str(int(s_new))

    def __repr__(self) -> str:
        return f"[{self.a}->{self.b}]"


class Oct:
    def __init__(self):
        pass

    def __call__(self, s):
        return oct(int(s))[2:]

    def __repr__(self) -> str:
        return "[oct]"


class Bksp:
    def __init__(self):
        pass

    def __call__(self, s):
        return str(int(s) // 10)

    def __repr__(self) -> str:
        return "[bksp]"


def callable_factory(s):
    match = re.match(r"(\d)$", s)
    if match is not None:
        return Append(match.group(1))
    match = re.match(r"/(\d)", s)
    if match is not None:
        return Divide(match.group(1))
    match = re.match(r"\*(\d)", s)
    if match is not None:
        return Multiply(match.group(1))
    match = re.match(r"(\d)..(\d)", s)
    if match is not None:
        return Replace(match.group(1), match.group(2))
    if s == "oct":
        return Oct()
    if s == "bksp":
        return Bksp()
    raise ValueError(f"Cannot Parse {s}")


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
    retval = []
    for x in lines[0].split(" "):
        x = x[1:-1]
        retval.append(callable_factory(x))
    print(retval)
    return retval


def bfs(fns, starting_locs, max_depth):
    explored = {x[0] for x in starting_locs}
    to_expand = deque(starting_locs)
    while len(to_expand) > 0:
        state, depth = to_expand.popleft()
        if depth == max_depth + 1:
            break
        g = Game(state, fns)
        new_moves = g.make_move()
        explored.add(state)
        for move in new_moves:
            if move in explored:
                continue
            to_expand.append((move, depth + 1))
    return explored


def part1(data):
    retval = bfs(data, [("0", 0)], 3)
    print(retval)
    return sum([int(x) for x in retval])


def part2(data):
    retval = bfs(data, [("0", 0)], float("inf"))
    print(retval)
    return sum([int(x) for x in retval])


if __name__ == "__main__":
    if sys.argv[1] in ("part1", "part2"):
        infile = f"day{DAY}.in"
    else:
        infile = f"day{DAY}.sample"

    if sys.argv[1] in ("part1", "test1"):
        fn = part1
    else:
        fn = part2
    start_time = datetime.datetime.now()
    data = parse_input(infile)
    retval = fn(data)
    end_time = datetime.datetime.now()
    print(f"{sys.argv[1]} Result: {retval}")
    elapsed_time = end_time - start_time
    print(f"Elapsed: {elapsed_time.total_seconds()}s")
