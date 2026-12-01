from collections import defaultdict


def part1():
    lines = [x.strip() for x in open("day01.in").readlines()]
    counter = defaultdict(int)
    for v in lines:
        counter[v] += 1
    l = sorted(counter.items(), key=lambda x: x[1], reverse=True)
    print(l[:5])
    vs = [int(x[0]) for x in l]
    print(vs[0] * vs[1] * vs[2])


def part2():
    lines = [x.strip() for x in open("day01.in").readlines()]
    counter = defaultdict(int)
    for v in lines:
        counter[v] += 1
    l = sorted(counter.items(), key=lambda x: x[1])
    print(l[:5])
    vs = [int(x[0]) for x in l]
    print(vs[0] * vs[1] * vs[2])


if __name__ == "__main__":
    # part1()
    part2()
