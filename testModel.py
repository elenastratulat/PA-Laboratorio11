from model.model import Model

m = Model()
m.build_graph(1960)
print(len(m.G.nodes()), "nodi,", len(m.G.edges()), "archi")
print(m.get_num_connected_components(), "componenti")