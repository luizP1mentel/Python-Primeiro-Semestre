'''Receba um valor inteiro. 
Verifique e mostre se é divisível por 2 e 3'''

# Declaração de variáveis
num = int(input("Insira um valor: "))

# Verifica se divisível por 2 e 3
if num % 2 == 0 and num % 3 == 0:
    print(f"O número {num} é divisível por 2 e 3")
else:
    print(f"O número {num} não é divisível por 2 e 3")