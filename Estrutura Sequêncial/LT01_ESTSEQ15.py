''' Receba os valores de 2 catetos de um triângulo retângulo. 
Calcule e mostre a hipotenusa.'''

#Declaração de variáveis
cateto1 = float(input("Insira o valor do primeiro cateto: "))
cateto2 = float(input("Insira o valor do segundo cateto: "))

#Processamento: Cálculo da hipotenusa
hipotenusa = (cateto1**2 + cateto2**2)**0.5

#Saída
print(f"O valor da Hipotenusa é: {hipotenusa:.2f}")