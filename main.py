"""
main.py
-------
Ponto de entrada do ETL de telefones.
Coloque o arquivo TXT na pasta data/ e rode: python main.py
"""

import sys
import logging

# Aponta o Python para a pasta src — resolve todos os imports
sys.path.insert(0, "src")

from pipeline import executar

# ── Logging ───────────────────────────────────────────────────────────────────
logging.basicConfig(
    level   = logging.INFO,
    format  = "%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt = "%H:%M:%S",
)

# ── Configuração ──────────────────────────────────────────────────────────────
ENTRADA = "data/telefones_com_erros.txt"
SAIDA   = "data/telefones_tratados.csv"

# ── Execução ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("─" * 50)
    print("  ETL Telefones")
    print("─" * 50)

    metricas = executar(ENTRADA, SAIDA)

    print("─" * 50)
    print(f"  Total      : {metricas['total']:,}")
    print(f"  Válidos    : {metricas['validos']:,} ({metricas['pct_validos']}%)")
    print(f"  Celulares  : {metricas['celulares']:,}")
    print(f"  Fixos      : {metricas['fixos']:,}")
    print(f"  Inválidos  : {metricas['invalidos']:,}")
    print(f"  Arquivo    : {SAIDA}")
    print("─" * 50)
