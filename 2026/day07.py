from functools import lru_cache
from frozendict import frozendict
import sys
import datetime
import numpy as np


DAY = "07"


class At:
    def __init__(self, label, r, c):
        self.name = "at"
        self.label = label
        self.r = r
        self.c = c

    def __hash__(self) -> int:
        return hash((self.name, self.r, self.c))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, At):
            return False
        return (self.r, self.c) == (value.r, value.c)

    def resolve(self, location_map):
        return self.r, self.c


class From:
    def __init__(self, label, r, c, relative):
        self.name = "from"
        self.label = label
        self.r = r
        self.c = c
        self.relative = relative

    def __hash__(self) -> int:
        return hash((self.name, self.r, self.c, self.relative))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, From):
            return False
        return (self.r, self.c, self.relative) == (value.r, value.c, value.relative)

    def resolve(self, location_map):
        l1 = location_map[self.relative]
        if l1 is None:
            return None
        return l1[0] + self.r, l1[1] + self.c


class Between:
    def __init__(self, label, a1, a2):
        self.name = "between"
        self.label = label
        self.a1 = a1
        self.a2 = a2

    def __hash__(self) -> int:
        return hash((self.name, self.a1, self.a2))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Between):
            return False
        return (self.a1, self.a2) == (value.a1, value.a2)

    def resolve(self, location_map):
        l1 = location_map[self.a1]
        l2 = location_map[self.a2]
        if l1 is None or l2 is None:
            return None
        r = (l1[0] + l2[0]) / 2.0
        c = (l1[1] + l2[1]) / 2.0
        return r, c

@lru_cache
def resolve_location(name, locations):
    spot = locations[name]
    if spot.name == "at":
        return spot.r, spot.c
    if spot.name == "from":
        other_loc = resolve_location(spot.relative, locations)
        return other_loc[0] + spot.r, other_loc[1] + spot.c
    if spot.name == "between":
        l1 = resolve_location(spot.a1, locations)
        l2 = resolve_location(spot.a2, locations)
        r = int((l1[0] + l2[0]) / 2.0)
        c = int((l1[1] + l2[1]) / 2.0)
        return r, c
    raise ValueError("Invalid Spot Type")


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
    retval = {}
    p2retval = []
    for line in lines:
        vals = line.split(" ")
        if "between" in vals:
            a1, a2 = vals[-3], vals[-1]
            retval[vals[0]] = Between(vals[0], a1, a2)
            p2retval.append(Between(vals[0], a1,a2))
            continue
        if "at" in vals:
            r, c = vals[-1].split(",")
            retval[vals[0]] = At(vals[0], int(r), int(c))
            p2retval.append(At(vals[0], int(r), int(c)))
            continue
        if "from" in vals:
            r, c = vals[2].split(",")
            retval[vals[0]] = From(vals[0], int(r), int(c), vals[-1])
            p2retval.append(From(vals[0], int(r), int(c), vals[-1]))
            continue
        raise ValueError(f"Unable to parse {line}")
    return frozendict(retval), p2retval


def part1(data):
    data, _ = data
    print(data)
    return resolve_location("SHOVEL", data)


def part2(data):
    """
    Setup system of equations
    Ax = b
    each line of the input is an equation
    each column is a variable
    x_i is (r,c) from x_j -> x_i - x_j = (r,c)
    x_i is at (r,c) -> x_i = (r,c)
    x_i is between x_j and x_k ->
        2x_i - x_j - x_k - x_k = 0
    """
    part1_answer = part1(data)
    _, data = data
    col_names = set()
    for line in data:
        col_names.add(line.label)
        if line.name == 'from':
            col_names.add(line.relative)
        if line.name == 'between':
            col_names.add(line.a1)
            col_names.add(line.a2)
    col_idx = {x:y for x,y in zip(col_names, range(len(col_names)))}
    rows, cols = (len(data), len(col_idx))
    A = np.zeros(shape=(rows, cols))
    b = np.zeros(shape=(rows, 2))
    for r, line in enumerate(data):
        if line.name == 'at':
            A[r][col_idx[line.label]] = 1
            b[r] = [line.r, line.c]
        if line.name == 'from':
            A[r][col_idx[line.label]] = 1
            A[r][col_idx[line.relative]] = -1
            b[r] = [line.r, line.c]
        if line.name == 'between':
            A[r][col_idx[line.label]] = 2
            A[r][col_idx[line.a1]] = -1
            A[r][col_idx[line.a2]] = -1

    x, residuals, rank, s = np.linalg.lstsq(A, b)
    print(x[col_idx['SHOVEL']], part1_answer)
    return x[col_idx['X']]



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
