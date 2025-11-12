"""
Define os tipos de caracteres que podem ser utilizadas para as passwords.
"""

import string


def obter_caracteres(
    incluir_maiusculas, incluir_minusculas, incluir_numeros, incluir_simbolos
):

    caracteres = ""

    if incluir_maiusculas:
        caracteres += string.ascii_uppercase

    if incluir_minusculas:
        caracteres += string.ascii_lowercase

    if incluir_numeros:
        caracteres += string.digits

    if incluir_simbolos:
        caracteres += string.punctuation

    return caracteres
