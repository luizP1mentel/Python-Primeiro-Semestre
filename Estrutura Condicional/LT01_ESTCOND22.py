'''Receba 2 valores inteiros e diferentes. Mostre seus valores em ordem crescente.'''

# Declaração váriaveis
num1 = int(input("Insira o primeiro número: "))
num2 = int(input("Insira o segundo número: "))

# Verifica se números iguais
if num1 - num2 != 0:
    # Verifica e mostra em ordem crescente
    if num1 > num2:
        print(f"Em ordem crescente: {num2} e {num1}")
    else:
        print(f"Em ordem crescente: {num1} e {num2}")
else:
    print("Ambos os números representam o mesmo valor")