"""
src/etl.py
----------
Extract, Transform, Load do pipeline de telefones.
"""

import csv
import logging
from pathlib import Path
from collections import Counter
#from parser import classificar, Telefone
# por isso:
from phone_parser import classificar, Telefone
logger = logging.getLogger(__name__)

CABECALHO = ['Numero_Original', 'Numero_Limpo', 'DDD',
             'Numero_Sem_DDD', 'Numero_Formatado', 'Tipo']


def extrair(caminho: str) -> list[Telefone]:
    """Lê o TXT linha a linha e retorna lista de Telefone."""
    path = Path(caminho)
    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    telefones = [classificar(linha.strip())
                 for linha in path.read_text(encoding='utf-8').splitlines()
                 if linha.strip()]

    logger.info(f"Extraídos {len(telefones):,} registros")
    return telefones


def transformar(telefones: list[Telefone]) -> dict:
    """Gera métricas do processamento."""
    total    = len(telefones)
    contagem = Counter(t.tipo for t in telefones)
    validos  = total - contagem.get('INVÁLIDO', 0)

    metricas = {
        "total":       total,
        "validos":     validos,
        "invalidos":   contagem.get('INVÁLIDO', 0),
        "celulares":   contagem.get('CELULAR', 0),
        "fixos":       contagem.get('FIXO', 0),
        "fixo_outros": contagem.get('FIXO/OUTROS', 0),
        "pct_validos": round(validos / total * 100, 1) if total else 0,
    }

    logger.info(f"Válidos: {validos:,}/{total:,} ({metricas['pct_validos']}%)")
    return metricas


def carregar(telefones: list[Telefone], caminho: str) -> str:
    """Exporta lista de Telefone para CSV compatível com Excel BR."""
    with open(caminho, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(CABECALHO)
        for t in telefones:
            writer.writerow([t.original, t.numero_limpo, t.ddd,
                             t.numero_sem_ddd, t.formatado, t.tipo])

    logger.info(f"Exportado: {caminho}")
    return caminho
