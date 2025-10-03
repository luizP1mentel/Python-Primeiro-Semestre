'''
Questão:
Receba um valor inteiro.
Verifique e mostre se é divisível por 2 e 3.
'''

# Procedimento para verificar divisibilidade
def verificar_divisibilidade():
    num = int(input("Insira um valor: "))

    if num % 2 == 0 and num % 3 == 0:
        print(f"O número {num} é divisível por 2 e 3")
    else:
        print(f"O número {num} não é divisível por 2 e 3")

# Chamada do procedimento
verificar_divisibilidade()
