import datetime
import sys

import networkx as nx

DAY = "06"


def parse_input(fname):
    with open(fname) as fin:
        lines = [x.strip() for x in fin]
    g = nx.Graph()
    for l in lines:
        v1, v2 = l.split('-')
        l2 = v2.split(',')
        for n in l2:
            # print(v1, n)
            g.add_edge(v1,n)
    return g

def get_corners(g: nx.Graph):
    retval = []
    for n in g.nodes:
        edges = g[n]
        if len(edges) == 2:
            retval.append(n)
    return retval

def part1(g):
    paths = {x[0]: x[1] for x in nx.all_pairs_bellman_ford_path_length(g)}
    corners = get_corners(g)
    table = {}
    for n in g.nodes:
        row = [paths[n][c] for c in corners]
        table[n] = max(row) - min(row)
    items = sorted(table.items(), key=lambda x: x[1])
    return items[0][0]

def find_grid_point(d1, d2, c):
    r = (d1 + d2 - c) / 2.0
    col = (d1 - d2 + c) / 2.0
    return int(r), int(col)


#The light with ID 1 goes at coordinates 47,30.
#The light with ID 2 goes at coordinates 29,59.
#The light with ID 3 goes at coordinates 56,35.
tl1 = (47,30)
tl2 = (29,59)
tl3 = (56,35)
def part2(g):
    corners = get_corners(g)
    paths = {x[0]: x[1] for x in nx.all_pairs_bellman_ford_path_length(g)}
    dims = set()
    for c1 in corners:
        for c2 in corners:
            if c1 == c2:
                continue
            dims.add(paths[c1][c2])
    diag_size = max(dims)
    for c1 in corners:
        for c2 in corners:
            if c1 == c2:
                continue
            if paths[c1][c2] == diag_size:
                continue
            width = paths[c1][c2]
            l1r, l1c = find_grid_point(paths[c1]['1'], paths[c2]['1'], width)
            dr, dc = tl1[0]-l1r, tl1[1]-l1c

            l2r, l2c = find_grid_point(paths[c1]['2'], paths[c2]['2'], width)
            if (l2r + dr, l2c + dc) != tl2:
                print(f"failed {c1}, {c2} on second light")
                continue
            l3r, l3c = find_grid_point(paths[c1]['3'], paths[c2]['3'], width)
            if (l3r + dr, l3c + dc) != tl3:
                print(f"failed {c1}, {c2} on third light")
                continue

            a2026 = find_grid_point(paths[c1]['2026'], paths[c2]['2026'], width)
            return a2026[0] + dr, a2026[1] + dc
    raise ValueError("No Solution")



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
