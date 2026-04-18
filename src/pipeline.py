"""
src/pipeline.py
---------------
Orquestrador do ETL de telefones.
"""

import logging
from etl import extrair, transformar, carregar

logger = logging.getLogger(__name__)


def executar(entrada: str, saida: str) -> dict:
    """
    Pipeline completo: TXT → tratamento → CSV.

    Parâmetros
    ----------
    entrada : caminho do TXT com números brutos
    saida   : caminho do CSV de saída

    Retorna
    -------
    dict com métricas do processamento
    """
    # Extract
    telefones = extrair(entrada)

    # Transform
    metricas = transformar(telefones)

    # Load
    carregar(telefones, saida)

    return metricas
