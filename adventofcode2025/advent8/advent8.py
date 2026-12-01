# Advent of code 2025, day 8
import networkx as nx
import math

# open file
input = open("advent8_input.txt", "r")
# input = open("advent8_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def distance(p1, p2):
    return math.sqrt((abs(p1[0]-p2[0])**2)+
                     (abs(p1[1]-p2[1])**2)+
                     (abs(p1[2]-p2[2])**2))

def part1():

    answer = 0

    points = []
    graph = nx.Graph()
    for input_line in input_array:
        splitcomma = input_line[:-1].split(",")
        points.append((int(splitcomma[0]),int(splitcomma[1]),int(splitcomma[2])))
        graph.add_node(points[-1])

    for n in range(len(points)-1):
        for m in range(n+1,len(points)):
            graph.add_edge(points[n], points[m], weight=distance(points[n], points[m]))

    print(graph)

    n_smallest = 1000
    # Make a new graph with n_smallest edges
    min_graph = nx.Graph()
    edges = sorted(graph.edges(data=True), key=lambda edge: edge[2].get('weight', 1))

    for n in range(n_smallest):
        node1 = edges[n][0]
        node2 = edges[n][1]
        min_graph.add_node(node1)
        min_graph.add_node(node2)
        min_graph.add_edge(node1,node2)

    sizes = [len(comp) for comp in sorted(nx.connected_components(min_graph), key=len, reverse=True)]
    print(sizes)

    answer = sizes[0] * sizes[1] * sizes[2]

    return answer

def part2():

    answer = 0

    points = []
    graph = nx.Graph()
    for input_line in input_array:
        splitcomma = input_line[:-1].split(",")
        points.append((int(splitcomma[0]),int(splitcomma[1]),int(splitcomma[2])))
        graph.add_node(points[-1])

    for n in range(len(points)-1):
        for m in range(n+1,len(points)):
            graph.add_edge(points[n], points[m], weight=distance(points[n], points[m]))

    print(graph)

    # Build a minimum graph until it contains all the nodes of the original graph
    min_graph = nx.Graph()
    edges = sorted(graph.edges(data=True), key=lambda edge: edge[2].get('weight', 1))

    n_nodes = graph.number_of_nodes()
    n = 0
    while (min_graph.number_of_nodes() != n_nodes):
        node1 = edges[n][0]
        node2 = edges[n][1]
        min_graph.add_node(node1)
        min_graph.add_node(node2)
        min_graph.add_edge(node1,node2)
        n += 1

    answer = node1[0] * node2[0]

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
