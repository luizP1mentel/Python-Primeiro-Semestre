''' Receba o ano de nascimento e o ano atual.
Calcule e mostre a sua idade e quantos anos terá daqui a 17 anos.'''
# Declaração de variáveis
ano_nascimento = int(input("Insira o ano de seu nascimento: \n"))
ano_atual = int(input("Insira o ano atual: \n"))

#Cálculo de idade e idade + 17.
idade = ano_atual - ano_nascimento
idade_futura = idade + 17

#Saída
print(f"Você tem {idade} anos de idade e, daqui 17 anos terá {idade_futura} anos.")
