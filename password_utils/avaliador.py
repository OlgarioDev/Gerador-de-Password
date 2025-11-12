import string


def avaliar_forca(password):

    pontuacao = 0

    # CRITERIO 1: Comprimento da password
    if len(password) >= 8:
        pontuacao += 1
    if len(password) >= 12:
        pontuacao += 1
    if len(password) >= 16:
        pontuacao += 1

    # CRITERIO 2: Contém letras minúsculas
    if any(c.islower() for c in password):
        pontuacao += 1

    # CRITERIO 3: Contém letras maiúsculas
    if any(c.isupper() for c in password):
        pontuacao += 1

    # CRITERIO 4: Contém números
    if any(c.isdigit() for c in password):
        pontuacao += 1

    # CRITERIO 5: Contém simbolos especiais
    if any(c in string.punctuation for c in password):
        pontuacao += 1

    # CLASSIFICAÇÃO
    if pontuacao <= 2:
        return "Fraca"
    elif pontuacao <= 4:
        return "Média"
    elif pontuacao <= 6:
        return "Forte"
    else:
        return "Muito Forte"
