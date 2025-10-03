'''
Mostre todas as possibilidades de 2 dados de forma que a soma tenha como 
resultado 7
'''

def soma_sete():
    # primeiro dado
    for dado1 in range(1, 7):
        # segundo dado
        for dado2 in range(1, 7):
            if dado1 + dado2 == 7:
                print(f"Dado1: {dado1}, Dado2: {dado2}")

# Chamada da função
soma_sete()
