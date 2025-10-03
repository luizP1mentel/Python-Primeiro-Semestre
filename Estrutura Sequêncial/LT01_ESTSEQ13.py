''' Receba a quantidade de alimento em quilos. 
Calcule e mostre quantos dias durará esse alimento sabendo que a pessoa consome 50g ao dia.'''

#Declaração variáveis
alimento_quilos = float(input("Insira a quantidade de alimentos em quilos: "))

#Processamento: Conversão quilos para gramas e quantidade de dias
alimento_gramas = alimento_quilos * 1000
dias = alimento_gramas/50

#Saída
print(f"Após a conversão de quilos para gramas, teremos {alimento_gramas:.2f} gramas de alimento, que durarão {dias:.2f} dias.")