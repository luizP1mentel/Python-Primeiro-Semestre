'''Receba a hora de início e de final de um jogo (HH,MM),
calcular o tempo do jogo em horas e minutos,
sabendo que o tempo máximo é menor que 24 horas e pode começar num dia e terminar noutro'''

# Declaração de variáveis
horas_inicio = int(input("Insira a hora de incio do jogo: "))
min_inicio = int(input("Insira o minuto de inicio do jogo"))
horas_fim = int(input("Insira a hora de fim do jogo: "))
min_fim = int(input("Insira o minuto de fim do jogo"))

if horas_fim > horas_inicio or (h_final == h_inicial and m_final >= m_inicial):
    horas = horas_inicio -  horas_fim
    minutos = min_fim - min_inicio
else:
    # Caso o jogo termine no dia seguinte
    horas = (24 - h_inicial) + h_final
    minutos = m_final - m_inicial

# Ajuste se os minutos ficarem negativos
if minutos < 0:
    minutos += 60
    horas -= 1

# Saída
print("Duração do jogo:", horas, "hora(s) e", minutos, "minuto(s)")