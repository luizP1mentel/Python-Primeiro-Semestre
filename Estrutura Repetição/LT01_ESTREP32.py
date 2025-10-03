''' Receba um número inteiro. Calcule e mostre o seu fatorial.'''
# Declaração Variáveis
numero = int(input("Digite um número inteiro: "))

# Indice
fatorial = 1
contador = 1

# Calcular fatorial
while contador <= numero:
    fatorial = fatorial * contador
    contador += 1

# Saída
print(f"O fatorial de {numero} é {fatorial}")
