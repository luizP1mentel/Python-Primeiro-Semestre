'''
Questão:
Receba a quantidade de horas trabalhadas, o valor por hora, o percentual de desconto e o número de dependentes.
Calcule o salário que será Horas Trabalhadas × Valor por Hora.
Calcule o Salário Líquido (= Salário Bruto – desconto).
A cada dependente será acrescido R$ 100 no Salário Líquido.
Exiba o salário a receber.
'''

# Procedimento para calcular o salário
def calcular_salario():
    # Entrada de dados
    horas_trab = int(input("Insira a quantidade de horas trabalhadas: "))
    valor_horas = float(input("Insira o valor por hora trabalhada: "))
    percentual_desconto = float(input("Insira o percentual de desconto: "))
    dependentes = int(input("Insira a quantidade de dependentes: "))

    # Processamento
    salario_bruto = valor_horas * horas_trab
    salario_liquido = salario_bruto - ((percentual_desconto / 100) * salario_bruto)
    salario_liquido += dependentes * 100

    # Saída
    print(f"O salário será de: R${salario_liquido:.2f}.")

# Chamada do procedimento
calcular_salario()
