import datetime
import sys

import numpy as np

DAY = "04"


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
        return lines


def split_word(s, l):
    retval = []
    while len(s) > 0:
        s_part, s = s[0:l], s[l:]
        retval.append(s_part)
    return np.array([list(x) for x in retval])


def part1_valid(m):
    for c in range(m.shape[1]):
        letter_set = set(m[:, c].tolist())
        letter_set.discard("?")
        if len(letter_set) > 1:
            return False
    return True


def solve1(barcode: str):
    cut_len = 1
    while cut_len < len(barcode):
        my_barcode = barcode
        while len(my_barcode) % cut_len != 0:
            my_barcode += "?"
        parts = split_word(my_barcode, cut_len)
        if part1_valid(parts):
            return parts.shape[1]
        cut_len += 1
    return len(barcode)


def part1(data):
    total = 0
    for l in data:
        retval = solve1(l)
        print(l, retval)
        total += solve1(l)
    return total


def part2(data):
    s = "".join(data)
    return solve1(s)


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
    print(f"Elapsed: {elapsed_time.microseconds / 10_000}ms")
