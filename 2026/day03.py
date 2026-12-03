import sys
import datetime

DAY = "03"


class Point(object):
    def __init__(self, r, c):
        self.r = r
        self.c = c

    def __hash__(self) -> int:
        return hash((self.r, self.c))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Point):
            return False
        return self.r == value.r and self.c == value.c


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
    squares = []
    for r in range(len(lines)):
        for c in range(len(lines[0])):
            if lines[r][c] == "#":
                squares.append(Point(r, c))
    return squares


def part1(data):
    print(f"{len(data)} squares")
    sq_set = set(data)
    total = 0
    for i in range(len(data)):
        s0 = data[i]
        for j in range(i + 1, len(data)):
            s1 = data[j]
            # s1 is right of s0
            if s1.c <= s0.c:
                continue
            # they are on the same row
            if s1.r != s0.r:
                continue
            dr = s1.c - s0.c
            p3 = Point(s0.r + dr, s0.c)
            if not p3 in sq_set:
                continue
            p4 = Point(s1.r + dr, s1.c)
            if not p4 in sq_set:
                continue
            total += 1
    return total


def part2(data):
    sq_set = set(data)
    total = 0
    for i in range(len(data)):
        s0 = data[i]
        for j in range(i + 1, len(data)):
            s1 = data[j]
            # s1 is right of s0
            if s1.c <= s0.c:
                continue
            # s1 is below s0
            if s1.r < s0.r:
                continue
            dc = s1.c - s0.c
            dr = s1.r - s0.r

            p3 = Point(s0.r + dc, s0.c - dr)
            if not p3 in sq_set:
                continue
            p4 = Point(s1.r + dc, s1.c - dr)
            if not p4 in sq_set:
                continue
            total += 1
    return total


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
    print(f"Elapsed: {elapsed_time.seconds}s")
