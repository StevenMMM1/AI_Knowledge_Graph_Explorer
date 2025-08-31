import networkx as nx

def save_graph(graph, path):
    nx.write_gml(graph, path)

def load_graph(path):
    return nx.read_gml(path)
