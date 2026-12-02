from collections import defaultdict

INFILE = "day02.in"

PATTERN = "roygbvroygbv"
distances = {}
for i in range(len(PATTERN)):
    for j in range(i + 1, len(PATTERN)):
        c1, c2 = PATTERN[i], PATTERN[j]
        if (c1, c2) in distances:
            continue
        distances[(c1, c2)] = j - i


def parse_input():
    lines = [x.strip() for x in open(INFILE).readlines()]
    return lines[0]


def solve1(program):
    starting_letter = "r"
    total = 0
    for c in program:
        total += distances[(starting_letter, c)]
        starting_letter = c
    return total


def test_part1():
    program = "roygbv"
    result = solve1(program)
    assert result == 11


def part1():
    data = parse_input()
    result = solve1(data)
    print(result)


def greedy_choice(current_char, options):
    largest_letter = None
    largest_step = -1
    for c2 in options.keys():
        if options[c2] == 0:
            continue
        d = distances[(current_char, c2)]
        if d > largest_step:
            largest_letter = c2
            largest_step = d
    if largest_letter is None:
        raise ValueError("No choice")
    return largest_step, largest_letter


def part2():
    data = parse_input()
    # data = "groovyyoyo"
    options = defaultdict(int)
    for c in data:
        options[c] += 1
    total = 0
    starting_letter = "r"
    while sum(options.values()) > 0:
        step_size, starting_letter = greedy_choice(starting_letter, options)
        options[starting_letter] -= 1
        total += step_size
    print(total)


if __name__ == "__main__":
    # part1()
    part2()
