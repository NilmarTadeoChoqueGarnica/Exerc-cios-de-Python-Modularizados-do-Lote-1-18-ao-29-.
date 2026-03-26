#Receba o tipo de investimento (1 = poupança e 2 = renda fixa) e o valor do investimento. Calcule e mostre o valor corrigido em 30 dias sabendo que a poupança = 3% e a renda fixa = 5%. Demais tipos não serão considerados.
#Declarar.
print ("Exercicio_mod_29")
def calcular_rendimento(investimento, valor):
    valor_corrigido = 0
    if investimento == 1:
        valor_corrigido = valor * 1.03
    elif investimento == 2:
        valor_corrigido = valor * 1.05
    else:
        return None
    return valor_corrigido
def main():
    investimento = int(input("Digite o tipo de investimento (1 = poupança ou 2 = renda fixa):"))
    valor = float(input("Digite o valor do investimento:"))
    resultado = calcular_rendimento(investimento, valor)
    if resultado is None:
        print ("Não é possível realizar a operação.")
    else:
        print (f"O valor corrigido é de: R$ {resultado:.2f}")
main ()
#Fim.