'''
Questão:
Receba 4 notas bimestrais de um aluno.
Calcule e mostre a média aritmética. Mostre a mensagem de acordo com a média:
a. Se a média for >= 6,0 exibir “APROVADO”;
b. Se a média for >= 3,0 E < 6,0 exibir “EXAME”;
c. Se a média for < 3,0 exibir “RETIDO”.
'''

# Procedimento para calcular média e situação
def verificar_media():
    nota1 = float(input("Insira a nota da Primeira avaliação: "))
    nota2 = float(input("Insira a nota da Segunda avaliação: "))
    nota3 = float(input("Insira a nota da Terceira avaliação: "))
    nota4 = float(input("Insira a nota da Quarta avaliação: "))

    media = (nota1 + nota2 + nota3 + nota4) / 4

    if media >= 6.0:
        print("APROVADO")
    elif media >= 3.0:
        print("EXAME")
    else:
        print("RETIDO")

# Chamada do procedimento
verificar_media()
