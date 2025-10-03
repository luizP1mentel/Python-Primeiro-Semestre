'''Receba o número da base e do expoente. Calcule e mostre o valor da 
potência.'''
# Declaração de Variáveis
base = int(input("Digite a base: "))
expoente = int(input("Digite o expoente: "))

# indice variáveis
resultado = 1
contador = 1

# Loop para calcular potência
while contador <= expoente:
    resultado *= base  # multiplica resultado pela base
    contador += 1

# Saída
print(f"{base} elevado a {expoente} é {resultado}")
