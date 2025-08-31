from flask import Flask, request, jsonify
import networkx as nx
from pyvis.network import Network

app = Flask(__name__)
graph = nx.DiGraph()

@app.route("/add_entity", methods=["POST"])
def add_entity():
    data = request.json
    entity = data.get("entity")
    if entity:
        graph.add_node(entity)
        return jsonify({"status": "ok", "entity": entity})
    return jsonify({"status": "error"}), 400

@app.route("/add_relation", methods=["POST"])
def add_relation():
    data = request.json
    source = data.get("source")
    target = data.get("target")
    relation = data.get("relation")
    if source and target and relation:
        graph.add_edge(source, target, relation=relation)
        return jsonify({"status": "ok"})
    return jsonify({"status": "error"}), 400

@app.route("/visualize", methods=["GET"])
def visualize():
    net = Network(directed=True)
    for node in graph.nodes:
        net.add_node(node, label=node)
    for source, target, data in graph.edges(data=True):
        net.add_edge(source, target, label=data.get("relation", ""))
    path = "graph.html"
    net.show(path)
    return jsonify({"status": "ok", "file": path})

if __name__ == "__main__":
    app.run(debug=True)
