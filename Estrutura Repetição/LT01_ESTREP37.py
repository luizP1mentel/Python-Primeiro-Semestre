''' Receba um número inteiro. Calcule e mostre a série de Fibonacci até o seu 
N’nésimo termo.'''
# Declaração Variáveis
Num = int(input("Digite o número de termos da série de Fibonacci: "))

# Inicializa os dois primeiros termos
termo1 = 0
termo2 = 1
contador = 1

# Verifica se N é válido
if Num <= 0:
    print("Digite um número maior que 0.")
else:
    print("Série de Fibonacci:")
    while contador <= Num:
        print(termo1, end=" ")
        proximo = termo1 + termo2
        termo1 = termo2
        termo2 = proximo
        contador += 1
