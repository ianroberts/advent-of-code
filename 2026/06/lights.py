import networkx as nx
from networkx.algorithms import shortest_path_length


def load_input():
    with open("input") as f:
        lines = [l.strip().split("-") for l in f]
        
    edges = [(int(l[0]), int(t)) for l in lines for t in l[1].split(",")]
    
    return edges


def main():
    edges = load_input()
    
    g = nx.Graph(edges)
    
    # for a complete square lattice, there should be four corners,
    # the nodes that are connected to only 2 others
    corners = [n for n, d in g.degree if d == 2]
    
    # the centre node is the one whose shortest paths to all four
    # corners are the same length
    path_lengths = {n: set() for n in g}
    for c in corners:
        for t, l in shortest_path_length(g, source=c).items():
            path_lengths[t].add(l)
            
    centre, _ = min(path_lengths.items(), key=lambda e: len(e[1]))
    
    print(f"Centre node is {centre}")
    
    # Find the two "edges" of the grid that meet at corners[0], by following
    # the chain of degree-3-or-less neighbours from each of the two neighbours of
    # the initial corner, stopping when we reach another corner
    c1_nbr = list(g.neighbors(corners[0]))
    axes = [{corners[0], c1_nbr[0]}, {corners[0], c1_nbr[1]}]
    for i in range(2):
        cur = c1_nbr[i]
        while g.degree[cur] == 3:
            cur = next(n for n in g.neighbors(cur) if n not in axes[i] and g.degree[n] < 4)
            axes[i].add(cur)
            
    print(f"Grid size = {len(axes[0])}x{len(axes[1])}")
            
    # The (possibly mis-oriented) coordinates for each node are now the shortest
    # path length from that node to the closest point on each of the two axes.
    # To compute this, we create a dummy node for each axis, connected to all the
    # real nodes on that axis, with weight labels so we can count distances to
    # one axis without the shortest path short-cutting through the other axis's
    # origin.
    origin0 = "axis0"
    origin1 = "axis1"
    for n in axes[0]:
        g.add_edge(origin0, n, w0=0, w1=10_000_000)
        
    for n in axes[1]:
        g.add_edge(origin1, n, w0=10_000_000, w1=0)
            
    coord0 = shortest_path_length(g, source=origin0, weight="w0")
    coord1 = shortest_path_length(g, source=origin1, weight="w1")
    
    print(f"light1: {coord0[1]}, {coord1[1]}")
    print(f"light2: {coord0[2]}, {coord1[2]}")
    print(f"light3: {coord0[3]}, {coord1[3]}")
    
    # To determine the orientation of the grid, we look at the vector
    # from light 1 to light 2 - in the required coordinate system this
    # should be -18 in the x direction and +29 in y.
    
    d0 = coord0[2] - coord0[1]
    d1 = coord1[2] - coord1[2]
    if abs(d0) == 29:
        # we need to swap the x and y axes
        coord0, coord1 = coord1, coord0
        axes[0], axes[1] = axes[1], axes[0]
        d0, d1 = d1, d0

    # Now we have the axes the right way round, work out the flip and
    # translate - if the delta from 1 to 2 has the wrong sign in a given
    # direction, then we need to count from the opposite side, i.e. replace
    # distance n by gridsize-n
    if d0 == 18:
        print("Need to flip X axis")
        coord0 = {n: len(axes[0]) - v for n, v in coord0.items()}
    if d1 == -29:
        print("Need to flip Y axis")
        coord1 = {n: len(axes[1]) - v for n, v in coord1.items()}
        
    # translation vector is now the difference between where light 1
    # is in the target system (47, 30) and where it is in our current
    # system
    translate0 = 47 - coord0[1]
    translate1 = 30 - coord1[1]
    print(f"Translation vector: {translate0},{translate1}")
    
    # And we can finally work out the location of 2026
    print(f"Light 2026 is at {coord0[2026]+translate0},{coord1[2026]+translate1}")
    
if __name__ == "__main__":
    main()
    