'''Receba 2 números inteiros. 
Verifique e mostre se o maior número é múltiplo do menor.'''

# Declaração de variáveis

Num1 = int(input("Insira o primeiro número: "))
Num2 = int(input("Insira o segundo número: "))

# Verifica numero maior
if Num1 > Num2:
    # Se Num1 maior
    if Num1 % Num2 == 0:
        print(f"O número {Num1} é múltiplo de {Num2}")
    else:
        print(f"O número {Num1} não é múltiplo de {Num2}")
elif Num1 < Num2:
    # Se Num2 maior
    if Num2 % Num1 == 0:
        print(f"O número {Num2} é múltiplo de {Num1}")
    else:
        print(f"O número {Num2} não é múltiplo de {Num1}")
else:
    print(f"Os números são iguais, logo {Num1} é múltiplo de {Num2}")