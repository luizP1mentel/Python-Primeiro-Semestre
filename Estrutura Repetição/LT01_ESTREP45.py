'''Calcule e mostre a série 1 – 2/4 + 3/9 – 4/16 + 5/25 + ... + 15/225'''
# Declaração variáveis
num = 1
soma = 0

# Loop até n = 15
while num <= 15:
    termo = num / (num ** 2)
    if num % 2 == 0:
        termo = -termo  # números pares recebem sinal negativo
    soma += termo
    num += 1

# Saída
print(f"A soma da série é: {soma:.4f}")
