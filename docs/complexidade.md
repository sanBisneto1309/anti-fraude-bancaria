# Documentação Técnica — Complexidade Assintótica

## Sistema Anti-Fraude Bancária

---

## 1. Visão Geral das Estruturas Implementadas

| Módulo | Estrutura | Arquivo |
|---|---|---|
| RF01 | Grafo Direcionado com Adjacency List | `src/graph.py` |
| RF02 | DFS com Coloração Tricolor | `src/cycle_detector.py` |
| RF03 | Hash Table com Sondagem Linear | `src/hash_table.py` |

---

## 2. RF01 — Grafo Direcionado

### Estrutura interna

O grafo é representado como um dicionário de adjacência:

```
nodes = {
    "id_no": {
        "id":      string,
        "tipo":    string,
        "nome":    string,
        "arestas": [ {"destino": id, "valor": float, "timestamp": string} ]
    }
}
```

### Por que Adjacency List e não Adjacency Matrix?

Uma **adjacency matrix** alocaria uma matriz de V × V posições, onde V é o número de nós.
Em um cenário com 100.000 CPFs/CNPJs, isso representaria 10 bilhões de células — inviável.

Um grafo bancário é **esparso**: cada entidade realiza poucas transações em relação ao total
de entidades existentes. A adjacency list aloca apenas as arestas que realmente existem.

### Complexidade

| Operação | Complexidade | Justificativa |
|---|---|---|
| `add_node` | O(1) | Inserção em dicionário Python (hash map interno) |
| `add_edge` | O(1) | Append em lista + verificação de existência O(1) |
| `get_neighbors` | O(1) | Acesso direto por chave no dicionário |
| Espaço total | O(V + E) | V nós + E arestas armazenadas |

Onde V = número de vértices (entidades) e E = número de arestas (transações).

---

## 3. RF02 — Detecção de Ciclos via DFS

### Algoritmo: Coloração Tricolor

Cada nó recebe uma cor durante a execução da DFS:

- **Branco** — nó ainda não visitado
- **Cinza** — nó em processamento (está na pilha de recursão atual)
- **Preto** — nó completamente processado

Um ciclo é detectado quando a DFS encontra uma aresta que aponta para um nó **cinza**,
pois isso significa que o nó já está no caminho atual — o dinheiro voltou ao ponto de origem.

### Por que DFS e não BFS?

A BFS explora em largura e não mantém o rastro do caminho atual na pilha de recursão.
A DFS mantém implicitamente a pilha de ancestrais, o que permite identificar exatamente
quais nós formam o ciclo e reconstruir o caminho completo.

### Tratamento de Edge Cases

- **Grafos desconectados**: o laço externo em `detectar()` itera sobre todos os nós e
  inicia uma nova DFS para cada componente não visitado, garantindo cobertura total.
- **Ciclos duplicados**: antes de registrar, verifica se o ciclo já foi detectado.
- **Nós externos**: arestas que apontam para nós não cadastrados são ignoradas com `continue`.

### Complexidade

| Operação | Complexidade | Justificativa |
|---|---|---|
| `detectar` | O(V + E) | Cada nó é visitado exatamente uma vez (branco → cinza → preto) |
| `_registrar_ciclo` | O(V) | No pior caso percorre todos os ancestrais |
| Espaço (cor) | O(V) | Um registro de cor por nó |
| Espaço (ancestral) | O(V) | Um registro de ancestral por nó |
| Espaço (pilha) | O(V) | Profundidade máxima da recursão |

A complexidade total da detecção de ciclos é **O(V + E)**, que é ótima para grafos esparsos,
pois não há como detectar ciclos sem visitar pelo menos todos os nós e arestas uma vez.

---

## 4. RF03 — Hash Table com Sondagem Linear

### Estrutura interna

```
buckets = [ None, None, (chave, [valor1, valor2]), None, ... ]
```

Array de tamanho fixo inicializado com `None`. Cada posição ocupada guarda uma tupla
`(chave, lista_de_valores)`, permitindo múltiplas entidades associadas à mesma chave.

### Função de Hash

```python
def _hash(self, key):
    total = 0
    for i, char in enumerate(str(key)):
        total += ord(char) * (i + 1)
    return total % self.capacity
```

Multiplica o valor ASCII de cada caractere pela sua posição, somando os resultados.
Isso distribui melhor as chaves do que uma soma simples de valores ASCII, reduzindo colisões.

### Resolução de Colisões: Sondagem Linear

Quando dois IPs/dispositivos geram o mesmo índice, o algoritmo avança sequencialmente
pelo array até encontrar um bucket vazio (`None`).

### Fator de Carga e Redimensionamento

O fator de carga (load factor) é a razão `size / capacity`. Quando ultrapassa **0.7**,
o método `_resize()` dobra a capacidade e reinsere todos os elementos.

**Por que isso é necessário?**

Com fator de carga próximo de 1.0, a sondagem linear precisa percorrer quase todo o array
para encontrar um bucket livre, degradando a complexidade de O(1) para O(N).
Mantendo o fator abaixo de 0.7, garante-se que sempre haja espaço suficiente para
a sondagem ser rápida na prática.

### Complexidade

| Operação | Caso médio | Pior caso | Justificativa |
|---|---|---|---|
| `insert` | O(1) amortizado | O(N) | Pior caso ocorre apenas durante resize |
| `get` | O(1) amortizado | O(N) | Pior caso com fator de carga = 1.0 |
| `_resize` | O(N) | O(N) | Reinsere todos os N elementos |
| Espaço total | O(N) | O(N) | Array proporcional ao número de elementos |

O `_resize` é O(N), mas ocorre com frequência exponencialmente decrescente
(capacity dobra a cada resize), resultando em custo amortizado O(1) por inserção.

---

## 5. Complexidade do Sistema Completo

| Fase | Complexidade | Descrição |
|---|---|---|
| Parser (leitura) | O(E) | Itera sobre todas as transações |
| Construção do grafo | O(V + E) | Insere V nós e E arestas |
| Detecção de ciclos | O(V + E) | DFS completa sobre o grafo |
| Detecção de anomalias | O(N) | Varre os buckets da hash table |
| Geração do output | O(resultados) | Serializa apenas os alertas encontrados |
| **Total** | **O(V + E)** | Dominado pela DFS |

### Comportamento no input_estresse.json

Para volumes massivos de dados, a complexidade O(V + E) garante que o sistema
escala linearmente — dobrar o número de transações dobra (aproximadamente) o tempo
de execução, sem explosão exponencial ou estouro de memória.

O uso de memória é O(V + E) para o grafo e O(N) para a hash table,
ambos lineares em relação ao volume de dados de entrada.

---

## 6. Decisões de Projeto e Trade-offs

### Por que não usar `dict` nativo para a hash table?

O `dict` do Python já é uma hash table otimizada. O objetivo do RF03 é demonstrar
o entendimento dos mecanismos internos: função de hash, resolução de colisões,
fator de carga e redimensionamento. A implementação manual expõe esses detalhes.

### Por que DFS iterativa não foi usada?

A DFS recursiva foi escolhida pela clareza do código e facilidade de manutenção
do dicionário de ancestrais. Para o `input_estresse.json`, grafos com profundidade
muito grande podem causar `RecursionError` em Python. A solução seria converter
para DFS iterativa com pilha explícita, mantendo a mesma complexidade O(V + E).

### Por que sondagem linear e não encadeamento (chaining)?

Sondagem linear tem melhor localidade de cache — os elementos estão em posições
contíguas do array, favorecendo o prefetch do processador. O encadeamento usa
listas ligadas que podem estar dispersas na memória, gerando mais cache misses.