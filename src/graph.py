class DirectedGraph:
    def __init__(self):
        self.nodes = {}  # O(1) de acesso por id

    def add_node(self, node_id, tipo, nome):
        if node_id not in self.nodes:
            self.nodes[node_id] = {
                "id":     node_id,
                "tipo":   tipo,
                "nome":   nome,
                "arestas": []
            }

    def add_edge(self, origem, destino, valor, timestamp):
        # garante que os nós existem antes de conectar
        if origem not in self.nodes:
            self.add_node(origem, "desconhecido", "")
        if destino not in self.nodes:
            self.add_node(destino, "desconhecido", "")

        self.nodes[origem]["arestas"].append({
            "destino":   destino,
            "valor":     valor,
            "timestamp": timestamp
        })

    def get_neighbors(self, node_id):
        if node_id not in self.nodes:
            return []
        return self.nodes[node_id]["arestas"]