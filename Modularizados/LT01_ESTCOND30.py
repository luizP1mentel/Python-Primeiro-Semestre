'''
Receba a data de nascimento e atual em ano, mês e dia. Calcule e mostre a 
idade em anos, meses e dias, considerando os anos bissextos
'''

# Função que calcula a idade
def calcular_idade(ano_nasc, mes_nasc, dia_nasc, ano_atual, mes_atual, dia_atual):
    anos = 0
    meses = 0
    dias = 0

    # Conta anos
    ano_temp = ano_nasc
    while ano_temp + 1 <= ano_atual:
        anos += 1
        ano_temp += 1

    # Conta meses
    mes_temp = mes_nasc
    while (mes_temp + 1) <= mes_atual:
        meses += 1
        mes_temp += 1
    if mes_temp > 12:
        mes_temp -= 12

    # Conta dias
    dia_temp = dia_nasc
    while (dia_temp + 1) <= dia_atual:
        dias += 1
        dia_temp += 1

    return anos, meses, dias

#Declaração Variáveis
ano_nasc = int(input("Ano de nascimento: "))
mes_nasc = int(input("Mês de nascimento: "))
dia_nasc = int(input("Dia de nascimento: "))

ano_atual = int(input("Ano atual: "))
mes_atual = int(input("Mês atual: "))
dia_atual = int(input("Dia atual: "))

# Chamada da função
anos, meses, dias = calcular_idade(ano_nasc, mes_nasc, dia_nasc, ano_atual, mes_atual, dia_atual)

# Saída
print(f"Idade: {anos} anos, {meses} meses e {dias} dias")
