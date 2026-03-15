def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def calculadora():
    print("=== Calculadora Simples ===")
    print("Operações disponíveis: + (soma) e - (subtração)")
    print("Digite 'sair' para encerrar\n")

    while True:
        entrada = input("Digite o cálculo (ex: 5 + 3 ou 10 - 4): ").strip()

        if entrada.lower() == "sair":
            print("Encerrando calculadora. Até logo!")
            break

        if "+" in entrada:
            partes = entrada.split("+")
            operacao = "+"
        elif "-" in entrada:
            partes = entrada.split("-", 1)
            operacao = "-"
        else:
            print("Operação inválida. Use + ou -\n")
            continue

        try:
            a = float(partes[0].strip())
            b = float(partes[1].strip())
        except (ValueError, IndexError):
            print("Entrada inválida. Tente novamente.\n")
            continue

        if operacao == "+":
            resultado = somar(a, b)
        else:
            resultado = subtrair(a, b)

        print(f"Resultado: {a} {operacao} {b} = {resultado}\n")


if __name__ == "__main__":
    calculadora()
