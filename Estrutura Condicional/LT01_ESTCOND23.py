'''Receba 3 valores obrigatoriamente em ordem crescente e um 4º valor não necessariamente em ordem. 
Mostre os 4 números em ordem crescente'''

# Exibindo condição ao usuário
print("Insira quatro valores, sendo três obrigatóriamente, em ordem crescente")

# Delaração de variáveis
num1 = float(input("Insira o primeiro valor: "))
num2 = float(input("Insira o segundo valor: "))
num3 = float(input("Insira o terceiro valor: "))
num4 = float(input("Insira o quarto valor: "))

# Verifica condição imposta ao usuário
if num1 < num2 < num3:
    # verifica ordem crescente
    if num4 < num1: # Se sequência inicada do primeiro número
        print(f"Em ordem crescente: {num4},{num1},{num2},{num3}")
    elif num1 < num4 < num2:
        print(f"Em ordem crescente: {num1},{num4},{num2},{num3}")
    elif num2 < num4 < num3:
        print(f"Em ordem crescente: {num1},{num2},{num4},{num3}")
    else:
        print(f"Em ordem crescente: {num1},{num2},{num3},{num4}")
elif num2 < num3 < num4:
    if num1 < num2: # Se sequência iniciada do segundo número
        print(f"Em ordem crescente: {num1},{num2},{num3},{num4}")
    elif num2 < num1 < num3:
        print(f"Em ordem crescente: {num2},{num1},{num3},{num4}")
    elif num3 < num1 < num4:
        print(f"Em ordem crescente: {num2},{num3},{num1},{num4}")
    else:
        print(f"Em ordem crescente: {num2},{num3},{num4},{num1}")
else:
    print("Não foi inserido três números na ordem crescente") 