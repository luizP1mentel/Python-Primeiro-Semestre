'''
Questão:
Calcule a quantidade de litros gastos em uma viagem, sabendo que o automóvel faz 12 km/l.
Receber o tempo de percurso e a velocidade média.
'''

# Procedimento para calcular litros gastos
def calcular_litros():
    tempo = float(input("Insira o tempo de percurso (em horas): "))
    velocidade_media = float(input("Insira a velocidade média (km/h): "))

    distancia = velocidade_media * tempo
    litros_gastos = distancia / 12

    print(f"Você gastará {litros_gastos:.2f} litros de combustível.")

# Chamada do procedimento
calcular_litros()
