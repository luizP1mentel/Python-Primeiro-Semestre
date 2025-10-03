'''
Questão:
Receba o número de voltas, a extensão do circuito (em metros) e o tempo de 
duração (minutos). Calcule e mostre a velocidade média em km/h.
'''

# Procedimento para calcular velocidade média
def calcular_velocidade_media():
    voltas = float(input("Insira a quantidade de voltas: "))
    metros = float(input("Insira a extensão do circuito (em metros): "))
    temp_min = int(input("Insira o tempo de duração (em min): "))

    if voltas <= 0:
        print("Número de voltas inválido!")
    elif metros <= 0:
        print("Extensão do circuito inválida!")
    elif temp_min <= 0:
        print("Tempo de duração inválido! Não pode ser zero ou negativo.")
    else:
        distancia_km = metros / 1000
        tempo_horas = temp_min / 60
        total_distancia = voltas * distancia_km

        velocidade_media = total_distancia / tempo_horas

        print(f"Distância total: {total_distancia:.2f} km")
        print(f"Tempo total: {tempo_horas:.2f} h")
        print(f"Velocidade média: {velocidade_media:.2f} km/h")

# Chamada do procedimento
calcular_velocidade_media()
