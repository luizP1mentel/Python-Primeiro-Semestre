'''
Questão:
Receba 2 números inteiros.
Verifique e mostre se o maior número é múltiplo do menor.
'''

# Procedimento para verificar múltiplo
def verificar_multiplo():
    Num1 = int(input("Insira o primeiro número: "))
    Num2 = int(input("Insira o segundo número: "))

    if Num1 > Num2:
        if Num1 % Num2 == 0:
            print(f"O número {Num1} é múltiplo de {Num2}")
        else:
            print(f"O número {Num1} não é múltiplo de {Num2}")
    elif Num1 < Num2:
        if Num2 % Num1 == 0:
            print(f"O número {Num2} é múltiplo de {Num1}")
        else:
            print(f"O número {Num2} não é múltiplo de {Num1}")
    else:
        print(f"Os números são iguais, logo {Num1} é múltiplo de {Num2}")

# Chamada do procedimento
verificar_multiplo()
