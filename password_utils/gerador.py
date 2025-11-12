"""
Lógica para gerar passwords aleatórias.
"""

import random
from password_utils.caracteres import obter_caracteres


def gerar_password(
    tamanho,
    incluir_maiusculas=True,
    incluir_minusculas=True,
    incluir_numeros=True,
    incluir_simbolos=True,
):

    caracteres = obter_caracteres(
        incluir_maiusculas, incluir_minusculas, incluir_numeros, incluir_simbolos
    )

    if not caracteres:
        raise ValueError("Deve selecionar pelo menos um tipo de caracteres!")

    lista_caracteres = [random.choice(caracteres) for _ in range(tamanho)]
    password = "".join(lista_caracteres)

    return password
