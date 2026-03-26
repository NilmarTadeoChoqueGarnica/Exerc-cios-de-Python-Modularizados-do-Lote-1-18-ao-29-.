#Receba 2 valores inteiros. Verifique e mostre se o maior número é múltiplo do menor.
#Declarar.
print ("Exercicio_mod_26")
valor_01 = 0
valor_02 = 0
def ler_valores():
    global valor_01, valor_02
    valor_01 = int(input("Digite o valor 01:"))
    valor_02 = int(input("Digite o valor 02:"))
def verificar():
    global valor_01, valor_02
    if valor_01 > valor_02:
        maior = valor_01
        menor = valor_02
    else:
        maior = valor_02
        menor = valor_01
    if menor == 0:
        print ("Não é possível verificar múltiplo com zero.")
    else:
        if maior % menor == 0:
            print ("O maior número é múltiplo do menor.")
        else:
            print ("O maior número não é múltiplo do menor.")
def main():
    ler_valores()
    verificar()
main ()
#Fim.