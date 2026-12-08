import sys
import datetime

DAY = "08"


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
        return lines


def part1(data):
    pass


def part2(data):
    pass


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
