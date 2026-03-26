#Receba 3 valores obrigatoriamente em ordem crescente e um quarto valor não necessariamente em ordem. Mostre os 4 números em ordem crescente.
#Declarar.
print ("Exercicio_mod_23")
valor_01 = 0
valor_02 = 0
valor_03 = 0
valor_04 = 0
def entrada():
    global valor_01, valor_02, valor_03, valor_04
    print ("Digite três valores obrigatoriamente em ordem crescente:")
    valor_01 = float(input("Digite o valor 01:"))
    valor_02 = float(input("Digite um valor maior que o valor 01:"))
    valor_03 = float(input("Digite um valor maior que o valor 02:"))
    print ("Digite um valor não necessariamente maior que o valor 03:")
    valor_04 = float(input("Digite o valor 04:"))
def ordenar():
    global valor_01, valor_02, valor_03, valor_04
    if valor_04 <= valor_01:
        print ("A ordem crescente entre esses valores é:", valor_04, valor_01, valor_02, valor_03)
    elif valor_04 <= valor_02:
        print ("A ordem crescente entre esses valores é:", valor_01, valor_04, valor_02, valor_03)
    elif valor_04 <= valor_03:
        print ("A ordem crescente entre esses valores é:", valor_01, valor_02, valor_04, valor_03)
    else:
        print ("A ordem crescente entre esses valores é:", valor_01, valor_02, valor_03, valor_04)
def main():
    entrada()
    ordenar()
main ()
#Fim.