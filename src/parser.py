import json

class Parser:
    def __init__(self, graph, hash_table):
        self.graph      = graph
        self.hash_table = hash_table

    def carregar(self, caminho_arquivo):
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            dados = json.load(f)

        # popula os nós
        for entidade in dados.get("entidades", []):
            self.graph.add_node(
                entidade["id"],
                entidade["tipo"],
                entidade["nome"]
            )

        # popula as arestas
        for transacao in dados.get("transacoes", []):
            self.graph.add_edge(
                transacao["origem"],
                transacao["destino"],
                transacao["valor"],
                transacao["timestamp"]
            )

        # popula a hash table com IPs e dispositivos
        for registro in dados.get("acessos", []):
            chave = registro["ip"] + "_" + registro["dispositivo"]
            self.hash_table.insert(chave, registro["entidade_id"])