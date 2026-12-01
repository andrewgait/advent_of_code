# Advent of code 2025, day 11
import networkx as nx

# open file
input = open("advent11_input.txt", "r")
# input = open("advent11_input_test1.txt", "r")
# input = open("advent11_input_test2.txt", "r")


input_array = []
# read string into array
for line in input:
    input_array.append(line)


def paths_between(graph, pt1, pt2):
    pt1_to_pt2 = []
    pt1_to_pt2_gen = nx.all_simple_paths(graph, pt1, pt2)
    pt1_to_pt2.extend(pt1_to_pt2_gen)
    return pt1_to_pt2

def part1():

    answer = 0

    graph = nx.DiGraph()
    # Add the out node
    graph.add_node("out")

    # Add the nodes
    for input_line in input_array:
        node = input_line.split(" ")[0][:-1]
        graph.add_node(node)

    print(graph)

    # Loop again and add the edges
    for input_line in input_array:
        splitspace = input_line[:-1].split(" ")
        for n in range(1, len(splitspace)):
            graph.add_edge(splitspace[0][:-1],splitspace[n])

    print(graph)

    # you_to_out = []
    # you_to_out_gen = nx.all_simple_paths(graph, "you", "out")
    # you_to_out.extend(you_to_out_gen)

    you_to_out = paths_between(graph, "you", "out")

    print(you_to_out)

    answer = len(you_to_out)

    return answer

from collections import deque

def count_paths(edges, V, src, dest):
    adj = [[] for _ in range(V)]
    inDeg = [0] * V

    # Create adjancecny list and
    # find in-degree
    for e in edges:
        adj[e[0]].append(e[1])
        inDeg[e[1]] += 1

    q = deque()
    for i in range(V):
        if inDeg[i] == 0:
            q.append(i)

    paths = [0] * V
    paths[src] = 1

    while q:
        u = q.popleft()

        # For each edge u->v, if number of
        # paths starting from source node to
        # u'th node is x, then the same paths
        # will be present for v'th node.
        for v in adj[u]:
            paths[v] += paths[u]
            inDeg[v] -= 1
            if inDeg[v] == 0:
                q.append(v)

    return paths[dest]


def part2():

    answer = 0

    graph = nx.DiGraph()
    # Add the out node
    graph.add_node("out")

    # Add the nodes
    for input_line in input_array:
        node = input_line.split(" ")[0][:-1]
        graph.add_node(node)

    print(graph)

    # Loop again and add the edges
    for input_line in input_array:
        splitspace = input_line[:-1].split(" ")
        for n in range(1, len(splitspace)):
            graph.add_edge(splitspace[0][:-1],splitspace[n])

    print(graph)

    # Two possibilities: svr -> dac -> fft -> out or svr -> fft -> dac -> out

    nodes = graph.nodes()
    n_nodes = len(graph.nodes())

    # Make a dict for node str to int:
    node_dict = dict()
    for idx, node in enumerate(nodes):
        node_dict[node] = idx

    edges = [(node_dict[edge[0]], node_dict[edge[1]]) for edge in graph.edges()]

    n_svr_dac = count_paths(edges, n_nodes, node_dict["svr"], node_dict["dac"])
    print(n_svr_dac)
    n_dac_fft = count_paths(edges, n_nodes, node_dict["dac"], node_dict["fft"])
    print(n_dac_fft)
    n_fft_out = count_paths(edges, n_nodes, node_dict["fft"], node_dict["out"])
    print(n_fft_out)

    svr_dac_fft_out = n_svr_dac * n_dac_fft * n_fft_out

    n_svr_fft = count_paths(edges, n_nodes, node_dict["svr"], node_dict["fft"])
    print(n_svr_fft)
    n_fft_dac = count_paths(edges, n_nodes, node_dict["fft"], node_dict["dac"])
    print(n_fft_dac)
    n_dac_out = count_paths(edges, n_nodes, node_dict["dac"], node_dict["out"])
    print(n_dac_out)

    svr_fft_dac_out = n_svr_fft * n_fft_dac * n_dac_out

    answer = svr_dac_fft_out + svr_fft_dac_out

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
