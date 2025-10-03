'''Receba um número. Calcule e mostre a série 1 + 1/2 + 1/3 + ... + 1/N'''
# Desclaração Variáveis
Num = int(input("Digite um número inteiro N: "))

# Indice variáveis
soma = 0
contador = 1

# somar a série
while contador <= Num:
    soma += 1 / contador
    contador += 1

# Saída
print(f"A soma da série 1 + 1/2 + ... + 1/{Num} é {soma:.4f}")
