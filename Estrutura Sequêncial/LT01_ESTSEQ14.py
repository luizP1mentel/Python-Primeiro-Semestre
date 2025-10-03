''' Receba 2 ângulos de um triângulo. 
Calcule e mostre o valor do 3º ângulo.'''

#Declaração varáveis
angulo1 = float(input("Insira o valor do primeiro ângulo: "))
angulo2 = float(input("Insira o valor do segundo ângulo: "))

#Processamento: ângulo 3
angulo3 = 180-(angulo1 + angulo2)

#Saída
print(f"O valor do terceiro ângulo é de: {angulo3:.2f}")