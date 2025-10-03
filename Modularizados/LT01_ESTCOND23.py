'''
Questão:
Receba 3 valores obrigatoriamente em ordem crescente e um 4º valor não necessariamente em ordem.
Mostre os 4 números em ordem crescente.
'''

# Procedimento para mostrar 4 números em ordem crescente
def ordenar_quatro_numeros():
    print("Insira quatro valores, sendo três obrigatoriamente em ordem crescente")

    num1 = float(input("Insira o primeiro valor: "))
    num2 = float(input("Insira o segundo valor: "))
    num3 = float(input("Insira o terceiro valor: "))
    num4 = float(input("Insira o quarto valor: "))

    if num1 < num2 < num3:
        if num4 < num1:
            print(f"Em ordem crescente: {num4},{num1},{num2},{num3}")
        elif num1 < num4 < num2:
            print(f"Em ordem crescente: {num1},{num4},{num2},{num3}")
        elif num2 < num4 < num3:
            print(f"Em ordem crescente: {num1},{num2},{num4},{num3}")
        else:
            print(f"Em ordem crescente: {num1},{num2},{num3},{num4}")
    elif num2 < num3 < num4:
        if num1 < num2:
            print(f"Em ordem crescente: {num1},{num2},{num3},{num4}")
        elif num2 < num1 < num3:
            print(f"Em ordem crescente: {num2},{num1},{num3},{num4}")
        elif num3 < num1 < num4:
            print(f"Em ordem crescente: {num2},{num3},{num1},{num4}")
        else:
            print(f"Em ordem crescente: {num2},{num3},{num4},{num1}")
    else:
        print("Não foi inserido três números na ordem crescente")

# Chamada do procedimento
ordenar_quatro_numeros()
