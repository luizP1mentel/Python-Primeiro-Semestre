'''
Questão:
Receba a hora de início e de final de um jogo (HH,MM),
calcule o tempo do jogo em horas e minutos,
sabendo que o tempo máximo é menor que 24 horas e pode começar num dia e terminar noutro.
'''

# Procedimento para calcular duração do jogo
def calcular_duracao_jogo():
    horas_inicio = int(input("Insira a hora de início do jogo: "))
    min_inicio = int(input("Insira o minuto de início do jogo: "))
    horas_fim = int(input("Insira a hora de fim do jogo: "))
    min_fim = int(input("Insira o minuto de fim do jogo: "))

    if horas_fim > horas_inicio or (horas_fim == horas_inicio and min_fim >= min_inicio):
        horas = horas_fim - horas_inicio
        minutos = min_fim - min_inicio
    else:
        # Caso o jogo termine no dia seguinte
        horas = (24 - horas_inicio) + horas_fim
        minutos = min_fim - min_inicio

    # Ajuste se os minutos ficarem negativos
    if minutos < 0:
        minutos += 60
        horas -= 1

    print("Duração do jogo:", horas, "hora(s) e", minutos, "minuto(s)")

# Chamada do procedimento
calcular_duracao_jogo()
