'''
Receba um número inteiro. Calcule e mostre a série de Fibonacci até o seu 
N’nésimo termo.
'''

# Função que calcula a série de Fibonacci
def fibonacci(N):
    # Inicializa os dois primeiros termos
    termo1 = 0
    termo2 = 1
    contador = 1
    serie = []

    # Verifica se N é válido
    if N <= 0:
        return serie

    # Gerar a série
    while contador <= N:
        serie.append(termo1)
        proximo = termo1 + termo2
        termo1 = termo2
        termo2 = proximo
        contador += 1

    return serie

# Declaração Variáveis
Num = int(input("Digite o número de termos da série de Fibonacci: "))

# Chamada da função
serie = fibonacci(Num)

# Saída
if serie:
    print("Série de Fibonacci:")
    for termo in serie:
        print(termo, end=" ")
else:
    print("Digite um número maior que 0.")
