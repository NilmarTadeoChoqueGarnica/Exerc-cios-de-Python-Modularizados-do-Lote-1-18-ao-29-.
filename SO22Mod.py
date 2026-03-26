#Receba 2 valores inteiros e diferentes. Mostre seus valores em ordem crescente.
#Declarar.
print ("Exercicio_mod_22")
valor_01 = 0
valor_02 = 0
def ler_valores():
    global valor_01, valor_02
    valor_01 = int(input("Digite o valor 01:"))
    valor_02 = int(input("Digite o valor 02, de preferência, diferente do valor 01:"))
def mostrar_ordem_crescente():
    global valor_01, valor_02
    if valor_01 < valor_02:
        print ("A ordem crescente desses valores é:", valor_01, valor_02)
    else:
        print ("A ordem crescente desses valores é:", valor_02, valor_01)
def main():
    ler_valores()
    mostrar_ordem_crescente()
main ()
#Fim.