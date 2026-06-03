class CycleDetector:
    def __init__(self, graph):
        self.graph    = graph
        self.cor      = {}       # id -> "branco" | "cinza" | "preto"
        self.ancestral = {}      # id -> quem me chamou
        self.ciclos   = []

    def detectar(self):
        # inicializa todos como inexplorados
        for node_id in self.graph.nodes:
            self.cor[node_id] = "branco"

        # inicia DFS em cada nó não visitado
        # (trata grafos desconectados — edge case do input_avancado)
        for node_id in self.graph.nodes:
            if self.cor[node_id] == "branco":
                self._dfs(node_id)

        return self.ciclos

    def _dfs(self, atual, pai=None):
        self.cor[atual]      = "cinza"
        self.ancestral[atual] = pai

        for aresta in self.graph.nodes[atual]["arestas"]:
            vizinho = aresta["destino"]

            if vizinho not in self.cor:
                continue  # nó externo desconhecido, ignora

            if self.cor[vizinho] == "cinza":
                # encontrou nó cinza = ciclo fechado!
                self._registrar_ciclo(atual, vizinho)

            elif self.cor[vizinho] == "branco":
                self._dfs(vizinho, atual)

        self.cor[atual] = "preto"

    def _registrar_ciclo(self, atual, inicio_ciclo):
        caminho = []
        no = atual

        # sobe pelos ancestrais até chegar no início do ciclo
        while no != inicio_ciclo:
            caminho.append(no)
            no = self.ancestral[no]

        caminho.append(inicio_ciclo)
        caminho.reverse()  # corrige a ordem invertida
        caminho.append(caminho[0])  # fecha o ciclo visualmente

        # evita registrar o mesmo ciclo duas vezes
        if caminho not in self.ciclos:
            self.ciclos.append(caminho)