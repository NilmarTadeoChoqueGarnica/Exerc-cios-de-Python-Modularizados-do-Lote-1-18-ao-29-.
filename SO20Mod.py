#Receba 3 coeficientes A, B e C de uma equação do segundo grau da fórmula AX^2+BX+C=0. Verifique e mostre a existência de raízes reais e se caso exista, calcule e mostre.
#Declarar.
print ("Exercicio_mod_20")
coef_A = 0.0
coef_B = 0.0
coef_C = 0.0
delta = 0.0
x1 = 0.0
x2 = 0.0
def ler_valores():
    global coef_A, coef_B, coef_C
    coef_A = float(input("Digite o valor do coeficiente A:"))
    coef_B = float(input("Digite o valor do coeficiente B:"))
    coef_C = float(input("Digite o valor do coeficiente C:"))
def calcular_delta():
    global coef_A, coef_B, coef_C, delta
    delta = (coef_B) **2 - 4 * coef_A * coef_C
def calcular_raizes():
    global coef_A, coef_B, delta, x1, x2
    if coef_A == 0:
        print ("Não é uma equação do segundo grau.")
    else:
        if delta < 0:
            print ("Não existem raízes reais.")
        elif delta == 0:
            x1 = (-coef_B)/(2 * coef_A)
            print ("Existe apenas um raiz real:", x1)
        else:
            x1 = (-coef_B + delta**0.5)/(2 * coef_A)
            x2 = (-coef_B - delta**0.5)/(2 * coef_A)
            print ("Existem duas raízes reais:", x1,"e", x2)
def main():
    ler_valores()
    calcular_delta()
    calcular_raizes()
main ()
#Fim.