from password_utils.gerador import gerar_password
from password_utils.avaliador import avaliar_forca


def obter_opcao(mensagem):

    while True:
        resposta = input(mensagem).strip().lower()

        if resposta in ["s", "n"]:
            return resposta == "s"

        print("Opção inválida! Escolha por favor 's' ou 'n'!")


def main():

    # Cabeçalho
    print("=" * 50)
    print("GERADOR DE PASSWORDS SEGURAS".center(50))
    print("=" * 50)
    print()

    # Passo 1: Solicitar o tamanho
    while True:
        try:
            tamanho = int(input("Qual o tamanho da password? (mínimo 6): "))

            if tamanho >= 6:
                break

            print("O tamanho mínimo é 6 caracteres!")

        except ValueError:
            print("Por favor, introduza um número válido!")

    # Passo 2: Escolher tipos de caracteres
    print()
    print("Escolha os tipos de caracteres a incluir:")
    print("-" * 50)

    incluir_maiusculas = obter_opcao("Incluir letras MAIUSCULAS? (s/n): ")
    incluir_minusculas = obter_opcao("Incluir letras MINUSCULAS? (s/n): ")
    incluir_numeros = obter_opcao("Incluir números? (s/n): ")
    incluir_simbolos = obter_opcao("Incluir símbolos especiais? (s/n): ")

    # Passo 3: gerar a password
    try:
        print()
        print("A gerar password...")

        password = gerar_password(
            tamanho,
            incluir_maiusculas,
            incluir_minusculas,
            incluir_numeros,
            incluir_simbolos,
        )

        # Passo 4: Mostrar os resultados
        print()
        print("=" * 50)
        print("RESULTADO".center(50))
        print("=" * 50)

        print(f"\nPassword gerada: {password}")
        print(f"Comprimento: {len(password)} caracteres")

        print(f"Força da password: {avaliar_forca(password)}")
        print()

    except ValueError as e:
        print(f"\nErro: {e}")
        return

    # Passo 5: Perguntar ao utilizar se quer gerar uma nova password
    print("=" * 50)
    continuar = obter_opcao("\nGerar outra password? (s/n): ")

    if continuar:
        print("\n" * 2)
        main()  # recursão em que a função chama-se a si própria

    else:
        print("\nObrigado por utilizar o meu gerador de passwords!")
        print("Mantenha as suas passwords seguras! 🔒")


if __name__ == "__main__":
    main()
