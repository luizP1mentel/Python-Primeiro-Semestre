'''
Questão:
Receba o tipo de investimento (1 = poupança e 2 = renda fixa) e o valor do 
investimento. Calcule e mostre o valor corrigido em 30 dias sabendo que a 
poupança = 3% e a renda fixa = 5%. Demais tipos não serão considerados.
'''

# Procedimento para calcular valor do investimento
def calcular_investimento():
    tipo_invest = int(input('''
Insira o tipo de investimento:
[1] Poupança
[2] Renda fixa
'''))
    valor_invest = float(input("Insira o valor do investimento: "))
    invest = valor_invest

    if tipo_invest == 1:
        invest = valor_invest * 1.03
    elif tipo_invest == 2:
        invest = valor_invest * 1.05
    else:
        print("Tipo de investimento inválido! O programa não fará o cálculo.")

    if tipo_invest == 1 or tipo_invest == 2:
        print(f"O valor investido, após 30 dias será de: {invest:.2f}")

# Chamada do procedimento
calcular_investimento()
