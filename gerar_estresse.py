import json
import random

def gerar_estresse():
    entidades = []
    transacoes = []
    acessos = []

    for i in range(1000):
        if i % 2 == 0:
            tipo = "pessoa_fisica"
        else:
            tipo = "pessoa_juridica"
        entidades.append({
            "id": str(i),
            "tipo": tipo,
            "nome": f"Entidade {i}"
        })

    for i in range(5000):
        origem = str(random.randint(0, 999))
        destino = str(random.randint(0, 999))
        if origem == destino:
            continue
        transacoes.append({
            "origem": origem,
            "destino": destino,
            "valor": round(random.uniform(100, 50000), 2),
            "timestamp": f"2024-01-{(i % 28) + 1:02d}T{(i % 24):02d}:00:00"
        })

    for i in range(10):
        a = str(i * 3)
        b = str(i * 3 + 1)
        c = str(i * 3 + 2)
        transacoes.append({"origem": a, "destino": b, "valor": 9000, "timestamp": "2024-02-01T10:00:00"})
        transacoes.append({"origem": b, "destino": c, "valor": 8500, "timestamp": "2024-02-01T10:01:00"})
        transacoes.append({"origem": c, "destino": a, "valor": 8000, "timestamp": "2024-02-01T10:02:00"})

    for i in range(500):
        ip = f"192.168.1.{i % 10}"
        dispositivo = f"Device{i % 10}"
        acessos.append({
            "ip": ip,
            "dispositivo": dispositivo,
            "entidade_id": str(i % 1000)
        })

    dados = {
        "entidades": entidades,
        "transacoes": transacoes,
        "acessos": acessos
    }

    with open("data/input_estresse.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=2, ensure_ascii=False)

    print(f"Gerado com sucesso!")
    print(f"Entidades:  {len(entidades)}")
    print(f"Transações: {len(transacoes)}")
    print(f"Acessos:    {len(acessos)}")

gerar_estresse()