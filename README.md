# Sistema Anti-Fraude Bancária

Detecção de lavagem de dinheiro baseada em análise de transferências rápidas,
implementado do zero sem bibliotecas de alto nível.

---

## Membros

| Nome | GitHub |
|---|---|
| Antonio | sanBisneto1309 |

---

## Projeto

Detecta dois padrões de fraude:

- **Ciclos de lavagem** — dinheiro que sai de uma entidade e retorna rapidamente
- **Anomalias de dispositivo** — mesmo IP/dispositivo associado a múltiplas entidades

---

## Estruturas Implementadas

| Estrutura | Arquivo | Requisito |
|---|---|---|
| Grafo Direcionado com Adjacency List | `src/graph.py` | RF01 |
| DFS com Coloração Tricolor | `src/cycle_detector.py` | RF02 |
| Hash Table com Sondagem Linear | `src/hash_table.py` | RF03 |

---

## Requisitos

- Python 3.8 ou superior
- Sem dependências externas — apenas biblioteca padrão do Python

---

## Como Executar

### Linux / Mac

```bash
bash run.sh data/input_basico.json data/output.json
```

### Windows

```cmd
python src/main.py data/input_basico.json data/output.json
```

### Diretamente com Python

```bash
python src/main.py <arquivo_input> <arquivo_output>
```

---

## Arquivos de Teste

| Arquivo | Descrição |
|---|---|
| `data/input_basico.json` | Cenário simples com 1 ciclo e 1 anomalia |
| `data/input_avancado.json` | Edge cases: nós desconectados, dados repetidos, ciclos múltiplos |
| `data/input_estresse.json` | Volume massivo para teste de performance |
| `data/output_esperado.json` | Gabarito oficial |

---

## Formato do Input

```json
{
  "entidades": [
    {"id": "111", "tipo": "pessoa_fisica", "nome": "João"}
  ],
  "transacoes": [
    {"origem": "111", "destino": "222", "valor": 5000, "timestamp": "2024-01-01T10:00:00"}
  ],
  "acessos": [
    {"ip": "192.168.1.1", "dispositivo": "iPhone13", "entidade_id": "111"}
  ]
}
```

## Formato do Output

```json
{
  "ciclos_detectados": [
    {"caminho": ["111", "222", "333", "111"], "tamanho": 3}
  ],
  "anomalias_ip": [
    {"ip": "192.168.1.1", "dispositivo": "iPhone13", "entidades": ["111", "222"]}
  ],
  "resumo": {
    "total_nos": 3,
    "total_ciclos": 1,
    "total_anomalias": 1
  }
}
```

---

## Documentação Técnica

Justificativas de complexidade assintótica em `docs/complexidade.md`.