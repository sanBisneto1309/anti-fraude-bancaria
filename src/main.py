import sys
import json
from graph          import DirectedGraph
from cycle_detector import CycleDetector
from hash_table     import HashTable
from parser         import Parser

def main():
    # lê argumentos da CLI
    if len(sys.argv) < 3:
        print("Uso: python main.py <input.json> <output.json>")
        sys.exit(1)

    caminho_input  = sys.argv[1]
    caminho_output = sys.argv[2]

    # inicializa as estruturas
    grafo      = DirectedGraph()
    hash_table = HashTable(capacity=64)
    parser     = Parser(grafo, hash_table)

    # carrega os dados
    parser.carregar(caminho_input)

    # RF02: detecta ciclos
    detector = CycleDetector(grafo)
    ciclos   = detector.detectar()

    # RF03: detecta anomalias de IP/dispositivo
    anomalias = detectar_anomalias(hash_table, grafo)

    # monta o output
    resultado = {
        "ciclos_detectados": [
            {"caminho": ciclo, "tamanho": len(ciclo) - 1}
            for ciclo in ciclos
        ],
        "anomalias_ip": anomalias,
        "resumo": {
            "total_nos":    len(grafo.nodes),
            "total_ciclos": len(ciclos),
            "total_anomalias": len(anomalias)
        }
    }

    # grava o output
    with open(caminho_output, "w", encoding="utf-8") as f:
        json.dump(resultado, f, indent=2, ensure_ascii=False)

    print(f"Concluído. {len(ciclos)} ciclo(s) e "
          f"{len(anomalias)} anomalia(s) encontrados.")

def detectar_anomalias(hash_table, grafo):
    anomalias = []

    for bucket in hash_table.buckets:
        if bucket is None:
            continue

        chave, entidades = bucket  # entidades já é uma lista

        if len(entidades) > 1:    # mais de uma entidade = anomalia
            ip, dispositivo = chave.split("_", 1)
            anomalias.append({
                "ip":          ip,
                "dispositivo": dispositivo,
                "entidades":   entidades
            })
        
    return anomalias

if __name__ == "__main__":
    main()