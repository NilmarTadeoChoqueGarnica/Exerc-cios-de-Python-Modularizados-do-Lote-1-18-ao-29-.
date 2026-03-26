#Receba um valor inteiro. Verifique e mostre se é divisível por 2 e 3.
#Declarar.
print ("Exercicio_mod_24")
valor = 0
def ler_valor():
    global valor
    valor = int(input("Digite um valor inteiro:"))
def verificar():
    global valor
    if valor % 2 == 0 and valor % 3 == 0:
        print ("O número é divisível por 2 e 3.")
    elif valor % 2 == 0:
        print ("O número é divisível somente por 2.")
    elif valor % 3 == 0:
        print ("O número é divisível somente por 3.")
    else:
        print ("O número não é divisível nem por 2 nem por 3.")
def main():
    ler_valor()
    verificar()
main ()
#Fim.