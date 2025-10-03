'''Calcule a quantidade de grãos contidos em um tabuleiro de xadrez onde:
Casa: 1 2 3 4 ... 64
Qdte: 1 2 4 8 ... N
'''
# Declaração Variáveis
casa = 1
grains = 1       # 1 grão na primeira casa
total = 0

# Loop pelas 64 casas
while casa <= 64:
    print(f"Casa {casa}: {grains} grão(s)")
    total += grains
    grains *= 2    # dobro de grãos na próxima casa
    casa += 1

# Saída
print(f"Total de grãos no tabuleiro: {total}")
