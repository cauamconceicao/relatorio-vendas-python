import csv
import os
import requests

def gerar_csv(vendedores, caminho="vendedores.csv"):
    with open(caminho, "w", newline="") as f:
        escritor = csv.writer(f)
        escritor.writerows(vendedores)
    print("CSV gerado!")

def ler_csv(caminho="vendedores.csv"):
    bateram_meta = []
    nao_bateram_meta = []
    with open(caminho, "r") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            nome = linha["nome"]
            vendas = int(linha["vendas"])
            meta = int(linha["meta"])
            if vendas >= meta:
                bateram_meta.append({"nome": nome, "vendas": vendas, "meta": meta})
            else:
                nao_bateram_meta.append({"nome": nome, "vendas": vendas, "meta": meta})
    print(f"Bateram a meta: {len(bateram_meta)} | Não bateram: {len(nao_bateram_meta)}")
    return bateram_meta, nao_bateram_meta

def gerar_relatorio(bateram_meta, nao_bateram_meta):
    os.makedirs("relatorios", exist_ok=True)
    with open("relatorios/relatorio.txt", "w", encoding="utf-8") as f:
        f.write("=== RELATÓRIO DE VENDAS ===\n\n")
        f.write("Bateram a meta:\n")
        for v in bateram_meta:
            f.write(f" - {v['nome']}: {v['vendas']} vendas (meta: {v['meta']})\n")
        f.write("\nNão bateram a meta:\n")
        for v in nao_bateram_meta:
            f.write(f" - {v['nome']}: {v['vendas']} vendas (meta: {v['meta']})\n")
    print("Relatório gerado em relatorios/relatorio.txt!")

def buscar_gerente():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users/1")
        usuario = response.json()
        gerente = usuario["name"]
        with open("relatorios/relatorio.txt", "a", encoding="utf-8") as f:
            f.write(f"\nRelatório enviado para: {gerente}\n")
        print(f"Dado externo obtido: {gerente}")
    except Exception as e:
        print(f"Erro ao obter dado externo: {e}")

def main():
    vendedores = [
        ["nome", "vendas", "meta"],
        ["Carlos", 42, 40],
        ["Ana", 35, 40],
        ["Bruno", 50, 45],
        ["Julia", 28, 30],
        ["Pedro", 60, 55],
    ]
    gerar_csv(vendedores)
    bateram_meta, nao_bateram_meta = ler_csv()
    gerar_relatorio(bateram_meta, nao_bateram_meta)
    buscar_gerente()
    print("\nProcesso finalizado!")

main()