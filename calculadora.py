#!/usr/bin/env python3
"""
Calculadora simples em Python com as quatro operações básicas.
Autor: TI Professional
"""


def soma(a: float, b: float) -> float:
    """Retorna a soma de dois números."""
    return a + b


def subtracao(a: float, b: float) -> float:
    """Retorna a subtração de dois números."""
    return a - b


def multiplicacao(a: float, b: float) -> float:
    """Retorna a multiplicação de dois números."""
    return a * b


def divisao(a: float, b: float) -> float:
    """
    Retorna a divisão de dois números.
    Lança ValueError se o divisor for zero.
    """
    if b == 0:
        raise ValueError("Erro: divisão por zero não é permitida.")
    return a / b


def exibir_menu() -> None:
    """Exibe o menu de operações disponíveis."""
    print("\n===============================")
    print("       CALCULADORA PYTHON      ")
    print("===============================")
    print("Escolha a operação desejada:")
    print("  1 - Soma")
    print("  2 - Subtração")
    print("  3 - Multiplicação")
    print("  4 - Divisão")
    print("  0 - Sair")
    print("===============================")


def obter_numero(prompt: str) -> float:
    """
    Solicita um número ao usuário com tratamento de erro.
    Continua pedindo até receber um valor numérico válido.
    """
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")


def main() -> None:
    """Função principal que controla o fluxo da calculadora."""
    operacoes = {
        "1": ("Soma", soma),
        "2": ("Subtração", subtracao),
        "3": ("Multiplicação", multiplicacao),
        "4": ("Divisão", divisao),
    }

    while True:
        exibir_menu()
        escolha = input("Digite o número da operação desejada: ").strip()

        if escolha == "0":
            print("\nEncerrando a calculadora. Até logo!")
            break

        if escolha not in operacoes:
            print("Opção inválida. Por favor, escolha entre 0, 1, 2, 3 ou 4.")
            continue

        nome_operacao, funcao = operacoes[escolha]

        numero1 = obter_numero("Digite o primeiro número: ")
        numero2 = obter_numero("Digite o segundo número: ")

        try:
            resultado = funcao(numero1, numero2)
            print(f"\nResultado da {nome_operacao.lower()}: {resultado:.2f}")
        except ValueError as e:
            print(f"\n{e}")


if __name__ == "__main__":
    main()
