import matplotlib.pyplot as plt
import math

class Graph:
    def __init__(self, vertices, locations, edges, edge_weights={}):
        self.vertices = vertices # set containing u, v
        self.vertex_locations = locations # dict with u: (x1, y1)
        self.edges = edges # set containing edges (u,v)
        self.edge_weights = edge_weights # dict with (u, v): dist
        self.generate_edge_weights()
    
    def generate_edge_weights(self):
        for i in self.edges:
            u, v = i[0], i[1]
            x1, y1 = self.vertex_locations[u][0], self.vertex_locations[u][1]
            x2, y2 = self.vertex_locations[v][0], self.vertex_locations[v][1]
            dist = round(math.sqrt((x1-x2)**2 + (y1-y2)**2),2)
            self.edge_weights[i] = dist
    
    def display_graph(self, display_weights=False, display_labels=False):
        plt.figure()

        # Plot vertices
        for v, (x, y) in self.vertex_locations.items():
            plt.scatter(x, y, color="black")

            if display_labels:
                plt.text(x + 0.05, y + 0.05, v, fontsize=10)

        # Plot edges
        for (u, v) in self.edges:
            x1, y1 = self.vertex_locations[u]
            x2, y2 = self.vertex_locations[v]

            plt.plot([x1, x2], [y1, y2], color="lightgrey")

            if display_weights:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                weight = self.edge_weights[(u, v)]
                plt.text(mx, my, str(weight), color="black", fontsize=9)

        plt.show()



vertices = {"A", "B", "C", "D"}
vertex_locations = {
    "A": (0, 0),
    "B": (1.5, 2.5),
    "C": (3, 7),
    "D": (4, 6)
}
edges = {("A", "B"), ("A", "C"), ("B", "C"), ("C", "D"), ("D", "A")}

G = Graph(vertices, vertex_locations, edges)
G.display_graph(False, True)