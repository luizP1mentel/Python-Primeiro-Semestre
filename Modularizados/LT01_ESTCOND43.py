'''
Calcule e mostre quantos anos serão necessários para que Ana seja maior que 
Maria sabendo que Ana tem 1,10 m e cresce 3 cm ao ano e Maria tem 1,5 m 
e cresce 2 cm ao ano.
'''

def anos_para_ana_maior():
    # Alturas iniciais (em metros)
    altura_ana = 1.10
    altura_maria = 1.50

    # Crescimento anual (em metros)
    crescimento_ana = 0.03
    crescimento_maria = 0.02

    # Indice anos
    anos = 0

    # Loop até Ana ser maior que Maria
    while altura_ana <= altura_maria:
        altura_ana += crescimento_ana
        altura_maria += crescimento_maria
        anos += 1

    return anos, altura_ana, altura_maria

# Chamada da função e saída
anos, altura_ana, altura_maria = anos_para_ana_maior()
print(f"Serão necessários {anos} anos para Ana ser maior que Maria.")
print(f"Altura de Ana: {altura_ana:.2f} m")
print(f"Altura de Maria: {altura_maria:.2f} m")
