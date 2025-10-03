'''Receba a temperatura em graus Celsius. Calcule e mostre a 
    sua temperatura convertida em fahrenheit F = (9*C+160) /5.'''

# Declaração variáveis
Celsius = float(input("Insira a temperatura em graus Celsius: "))

# Exibir resultados
print(f"A conversão de {Celsius}°C para fahrenheit será de: {(9*Celsius+160)/5:.2f}°F")