from functools import lru_cache
from frozendict import frozendict
import sys
import datetime


DAY = "07"


class At:
    def __init__(self, r, c):
        self.name = "at"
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
    def __init__(self, r, c, relative):
        self.name = "from"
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
    def __init__(self, a1, a2):
        self.name = "between"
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

class Along:
    def __init__(self, a1, a2):
        self.name = "along"
        self.a1 = a1
        self.a2 = a2

    def __hash__(self) -> int:
        return hash((self.name, self.a1, self.a2))

    def __eq__(self, value: object, /) -> bool:
        if not isinstance(value, Along):
            return False
        return (self.a1, self.a2) == (value.a1, value.a2)

    def resolve(self, location_map):
        l1 = location_map[self.a1]
        l2 = location_map[self.a2]
        if l1 is None or l2 is None:
            return None
        dr = l2[0] - l1[0]
        dc = l2[1] - l1[1]
        return l2[0] + dr, l2[1] + dc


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
    for line in lines:
        vals = line.split(" ")
        if "between" in vals:
            a1, a2 = vals[-3], vals[-1]
            retval[vals[0]] = Between(a1, a2)
            continue
        if "at" in vals:
            r, c = vals[-1].split(",")
            retval[vals[0]] = At(int(r), int(c))
            continue
        if "from" in vals:
            r, c = vals[2].split(",")
            retval[vals[0]] = From(int(r), int(c), vals[-1])
            continue
        raise ValueError(f"Unable to parse {line}")
    return frozendict(retval)


def part1(data):
    print(data)
    return resolve_location("SHOVEL", data)


def count_resolved_locations(location_map):
    total = 0
    for v in location_map.values():
        if v is not None:
            total += 1
    return total


def resolve_locations2(full_relationships, location_map):
    progress = False
    for spot, resolvers in full_relationships.items():
        if location_map[spot] is not None:
            continue
        print(f'attempting to resolve {spot}')
        for resolver in resolvers:
            location = resolver.resolve(location_map)
            if location is not None:
                location_map[spot] = location
                progress = True
    return progress



def part2(data):
    # Fill full_data with reverse relationships
    full_relationships = {k: [v] for k, v in data.items()}
    for k, v in data.items():
        if v.name == "at":
            continue
        if v.name == "from":
            dr, dc = v.r, v.c
            if v.relative not in full_relationships:
                full_relationships[v.relative] = []
            full_relationships[v.relative].append(From(-dr, -dc, k))
        if v.name == "between":
            if v.a1 not in full_relationships:
                full_relationships[v.a1] = []
            if v.a2 not in full_relationships:
                full_relationships[v.a2] = []
            full_relationships[v.a1].append(Along(v.a2, k))
            full_relationships[v.a2].append(Along(v.a1, k))

    location_map = {}
    for key in full_relationships:
        try:
            r, c = resolve_location(key, data)
            location_map[key] = (r, c)
        except Exception as e:
            location_map[key] = None
    while True:
        made_progress = resolve_locations2(full_relationships, location_map)
        if not made_progress:
            break


    return location_map["X"]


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
