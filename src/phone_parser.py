"""
src/parser.py
-------------
Limpeza e classificação de números de telefone brasileiros.
"""

import re
from dataclasses import dataclass


@dataclass
class Telefone:
    original:       str
    numero_limpo:   str
    ddd:            str
    numero_sem_ddd: str
    formatado:      str
    tipo:           str  # CELULAR | FIXO | FIXO/OUTROS | INVÁLIDO


def limpar(numero: str) -> str:
    """Remove tudo que não for dígito."""
    return re.sub(r'[^0-9]', '', numero)


def classificar(original: str) -> Telefone:
    """
    Limpa e classifica um número de telefone.

    Regras:
        11 dígitos + começa com 9 após DDD → CELULAR   (DD) 9XXXX-XXXX
        10 dígitos                          → FIXO      (DD) XXXX-XXXX
        11 dígitos + não começa com 9       → FIXO/OUTROS
        fora do padrão                      → INVÁLIDO
    """
    limpo   = limpar(original)
    tamanho = len(limpo)
    ddd     = limpo[:2] if tamanho >= 10 else ''
    sem_ddd = limpo[2:] if tamanho >= 10 else ''

    if tamanho == 11 and limpo[2] == '9':
        return Telefone(original, limpo, ddd, sem_ddd,
                        f"({ddd}) {sem_ddd[:5]}-{sem_ddd[5:]}", 'CELULAR')

    elif tamanho == 10:
        return Telefone(original, limpo, ddd, sem_ddd,
                        f"({ddd}) {sem_ddd[:4]}-{sem_ddd[4:]}", 'FIXO')

    elif tamanho == 11:
        return Telefone(original, limpo, ddd, sem_ddd,
                        f"({ddd}) {sem_ddd[:5]}-{sem_ddd[5:]}", 'FIXO/OUTROS')

    else:
        return Telefone(original, limpo, '', '', '', 'INVÁLIDO')
