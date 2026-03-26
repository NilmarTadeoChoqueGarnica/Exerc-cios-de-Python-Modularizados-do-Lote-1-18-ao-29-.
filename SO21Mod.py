#Receba 4 notas bimestrais de um aluno. Calcule e mostre a média aritmética. Mostre a mensagem de acordo com a média.
#Declarar.
print ("Exercicio_mod_21")
nota_01 = 0.0
nota_02 = 0.0
nota_03 = 0.0
nota_04 = 0.0
media = 0.0
def ler_notas():
    global nota_01, nota_02, nota_03, nota_04
    nota_01 = float(input("Digite o valor da primeira nota:"))
    nota_02 = float(input("Digite o valor da segunda nota:"))
    nota_03 = float(input("Digite o valor da terceira nota:"))
    nota_04 = float(input("Digite o valor da quarta nota:"))
def calcular_media():
    global nota_01, nota_02, nota_03, nota_04, media
    media = (nota_01 + nota_02 + nota_03 + nota_04)/4
def mostrar_resultado():
    global media
    print ("A média é:", media)
    if media >= 6.0:
        print ("Aprovado")
    elif media >= 3.0:
        print ("Exame")
    else:
        print ("Retido")
def main():
    ler_notas()
    calcular_media()
    mostrar_resultado()
main ()
#Fim.