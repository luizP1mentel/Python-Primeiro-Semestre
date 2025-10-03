'''
Receba 2 números inteiros. Verifique e mostre todos os números primos 
existentes entre eles.
'''

# Função para mostrar primos entre dois números
def primos_entre():
    # Declaração Variáveis
    num1 = int(input("Digite o primeiro número: "))
    num2 = int(input("Digite o segundo número: "))

    # Valida menor e maior
    if num1 < num2:
        menor = num1
        maior = num2
    else:
        menor = num2
        maior = num1

    print(f"Números primos entre {menor} e {maior}:")
    # percorre os números do intervalo
    atual = menor
    while atual <= maior:
        if atual > 1:  # Valida menor que 2
            divisores = 0
            contador = 1
            while contador <= atual:
                if atual % contador == 0:
                    divisores += 1
                contador += 1
            if divisores == 2:
                print(atual)
        atual += 1

# Chamada da função
primos_entre()
