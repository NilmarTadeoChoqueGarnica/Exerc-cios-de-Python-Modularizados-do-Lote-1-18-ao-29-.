#Receba dois valores inteiros. Calcule e mostre o resultado da diferença do maior pelo menor valor.
#Declarar.
print ("Exercicio_mod_18")
valor_01 = 0
valor_02 = 0
diferenca = 0
def ler_valores():
    global valor_01, valor_02
    valor_01 = int(input("Digite o valor 01:"))
    valor_02 = int(input("Digite o valor 02:"))
def calcular_diferenca():
    global valor_01, valor_02, diferenca
    if valor_01 > valor_02:
        diferenca = valor_01 - valor_02
    else:
        diferenca = valor_02 - valor_01
def mostrar_resultado():
    global diferenca
    print ("A diferença do maior valor pelo menor valor é:", diferenca)
def main():
    ler_valores()
    calcular_diferenca()
    mostrar_resultado()
main ()
#Fim.