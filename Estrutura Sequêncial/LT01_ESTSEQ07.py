'''Receba os valores do comprimento, largura e altura de um paralelepípedo.
    Calcule e mostre seu volume.'''

# Declaração variáveis
largura = float(input("Insira o valor da largura do paralelepípedo: "))
altura = float(input("Insira o valor da altura: "))
comprimento = float(input("Insira o valor do comprimento: "))

#Calcular Volume
volume = largura*comprimento*altura

# Exibir resultado
print(f"O volume do paralelepípedo é: {volume:.2f}")