#Receba dois valores reais. Calcule e mostre o maior deles.
#Declarar.
print ("Exercicio_mod_19")
valor_01 = 0.0
valor_02 = 0.0
maior_valor = 0.0
def ler_valores():
    global valor_01, valor_02
    valor_01 = float(input("Digite o valor 01:"))
    valor_02 = float(input("Digite o valor 02:"))
def calcular_maior():
    global valor_01, valor_02, maior_valor
    if valor_01 > valor_02:
        maior_valor = valor_01
    else:
        maior_valor = valor_02
def mostrar_resultado():
    global maior_valor
    print ("O maior valor entre esses valores é:", maior_valor)
def main():
    ler_valores()
    calcular_maior()
    mostrar_resultado()
main ()
#Fim.