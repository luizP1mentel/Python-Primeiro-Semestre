'''Receba os valores em x e y. Efetua a troca de seus
    valores e mostre seus conteúdos.'''

# Declaração variáveis
x = input("Digite um valor para X: ")
y = input("Digite um valor para Y: ")

# Distribuição de valores
mediador = x
x = y
y = mediador

# Exibir resultado
print(f"Após a troca de valores, X e Y possuem, respectivamente, os valores: {x} e {y}")