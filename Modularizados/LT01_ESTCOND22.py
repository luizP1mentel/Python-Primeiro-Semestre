'''
Questão:
Receba 2 valores inteiros e diferentes. Mostre seus valores em ordem crescente.
'''

# Procedimento para mostrar valores em ordem crescente
def mostrar_ordenados():
    num1 = int(input("Insira o primeiro número: "))
    num2 = int(input("Insira o segundo número: "))

    if num1 != num2:
        if num1 > num2:
            print(f"Em ordem crescente: {num2} e {num1}")
        else:
            print(f"Em ordem crescente: {num1} e {num2}")
    else:
        print("Ambos os números representam o mesmo valor")

# Chamada do procedimento
mostrar_ordenados()
