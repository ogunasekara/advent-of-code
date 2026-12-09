import networkx as nx

class LightingGrid:
    def __init__(self, manual):
        self.graph = self.create_graph(manual)

    def create_graph(self, manual):
        edge_list = []
        for line in manual:
            val1, vals = line.split('-')
            for val in vals.split(','):
                edge_list.append((int(val1), int(val)))
        
        return nx.Graph(edge_list)

    def get_center(self):
        vertex_nodes = [n for n in self.graph.nodes() if len(self.graph[n]) == 2]

        for node in self.graph.nodes():
            v_dist = None
            equal_distances = True
            for v_node in vertex_nodes:
                dist = nx.shortest_path_length(self.graph, node, v_node)
                if not v_dist:
                    v_dist = dist
                elif v_dist != dist:
                    equal_distances = False
            if equal_distances:
                return node
            

def read_manual(filename):
    manual = []
    with open(filename, "r") as file:
        for line in file:
            manual.append(line.strip())
    return manual

def main():
    filename = "./p1-input.txt"
    manual = read_manual(filename)

    lighting_grid = LightingGrid(manual)
    print(lighting_grid.get_center())
    

if __name__ == '__main__':
    main()
