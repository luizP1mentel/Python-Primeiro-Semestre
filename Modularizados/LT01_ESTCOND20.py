'''
Questão:
Receba 3 coeficientes A, B, C de uma equação do Segundo grau da fórmula AX²+BX+C=0.
Verifique e mostre a existência de raízes reais se caso exista, calcule e mostre.
'''

# Procedimento para resolver equação do 2º grau
def resolver_equacao_segundo_grau():
    valorA = float(input("Insira o valor de A: "))
    valorB = float(input("Insira o valor de B: "))
    valorC = float(input("Insira o valor de C: "))

    Delta = (valorB**2) - (4*valorA*valorC)

    if Delta < 0:
        print("Não existe raízes reais que satisfaçam essa operação")
    else:
        raiz1 = (-valorB - Delta**0.5) / (2*valorA)
        raiz2 = (-valorB + Delta**0.5) / (2*valorA)
        print(f"Os valores de X são: {raiz1:.2f} e {raiz2:.2f}")

# Chamada do procedimento
resolver_equacao_segundo_grau()
