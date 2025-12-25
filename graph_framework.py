import matplotlib.pyplot as plt
import math
from collections import defaultdict

def node_distance(Node1, Node2):
    x1, y1 = Node1.position[0], Node1.position[1]
    x2, y2 = Node2.position[0], Node2.position[1]
    return round(math.sqrt((x1-x2)**2 + (y1-y2)**2),2)

class Graph:
    def __init__(self, nodes = {}, edges = {}):
        self.nodes = nodes
        self.edges = edges
        self.incidence = defaultdict(list)
        self.no_nodes = 0
        self.adj = None
    
    def add_node(self, name, position):
        self.nodes[name] = Node(name, position)
        self.no_nodes += 1
    
    def add_edge(self, u, v, weight=None):
        if u.name not in self.nodes or v.name not in self.nodes:
            raise ValueError("Both nodes must exist")

        if weight is None:
            weight = node_distance(u, v)

        self.edges[(u, v)] = weight
        self.edges[(v, u)] = weight  # undirected
    
    def create_incidence(self):
        for i in self.edges.keys():
            u = i[0]
            v = i[1]
            self.incidence[u].append(v)

    def draw_graph(self):
        plt.figure(figsize=(6, 6))

        for (u, v), w in self.edges.items():
            x = [u.position[0], v.position[0]]
            y = [u.position[1], v.position[1]]
            plt.plot(x, y, color="lightgrey", zorder=1)

            mx = (x[0] + x[1]) / 2
            my = (y[0] + y[1]) / 2
            plt.text(mx, my, w, fontsize=9, color="black")

        for node in self.nodes.values():
            plt.scatter(node.position[0], node.position[1],
                        s=200, color="steelblue", zorder=2)
            plt.text(node.position[0] + 0.05,
                    node.position[1] + 0.05,
                    node.name,
                    fontsize=12)

        plt.show()


class Node:
    def __init__(self, name, position):
        self.name = name
        self.position = position
    
    def __repr__(self):
        return f'{self.name}'

# create graph
G = Graph()

# add nodes (name, (x, y))
G.add_node("A", (0, 0))
G.add_node("B", (3, 0))
G.add_node("C", (0, 4))

# add edges (using Node objects from G.nodes)
G.add_edge(G.nodes["A"], G.nodes["B"])
G.add_edge(G.nodes["A"], G.nodes["C"])
G.add_edge(G.nodes["B"], G.nodes["C"])

# build incidence list
G.create_incidence()
G.draw_graph()