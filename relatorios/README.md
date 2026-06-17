# 📊 Relatório de Vendas — Python

Script de automação em Python que processa dados de vendedores, gera relatórios automáticos e integra com API externa.

## 🚀 Funcionalidades

- Gera CSV com dados dos vendedores
- Calcula automaticamente quem bateu a meta
- Gera relatório `.txt` com o resumo
- Integra com API externa para buscar dados adicionais
- Tratamento de erros com `try/except`

## 🛠️ Tecnologias

- Python 3.14
- `csv` — leitura e escrita de planilhas
- `os` — automação de arquivos e pastas
- `requests` — integração com API externa

## ▶️ Como rodar

1. Instala a dependência:
```bash
pip install requests
```

2. Roda o script:
```bash
py relatorio_vendas.py
```

## 📁 Estrutura gerada

```
relatorios/
└── relatorio.txt   # relatório final
vendedores.csv      # dados de entrada
```