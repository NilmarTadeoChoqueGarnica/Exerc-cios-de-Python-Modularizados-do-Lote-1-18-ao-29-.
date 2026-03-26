#Receba o preço atual e a média mensal de um produto. Calcule e mostre o novo preço sabendo que: ... . OBS.: para outras condições, preço novo será igual ao preço atual.
#Declarar.
print ("Exercicio_mod_28")
def ler_dados():
    venda_mensal = float(input("Digite o valor da média mensal:"))
    preco_atual = float(input("Digite o valor do preço atual:"))
    return venda_mensal, preco_atual
def calcular_preco_novo(venda_mensal, preco_atual):
    if venda_mensal < 500 and preco_atual < 30:
        preco_novo = preco_atual * 1.10
    elif (500 <= venda_mensal < 1000) and (30 <= preco_atual < 80):
        preco_novo = preco_atual * 1.15
    elif venda_mensal >= 1000 and preco_atual >= 80:
        preco_novo = preco_atual * 0.95
    else:
        preco_novo = preco_atual
    return preco_novo
def mostrar_resultado(preco_atual, preco_novo):
    print (f"O preço atual é: R$ {preco_atual:.2f}")
    print (f"O preço novo é: R$ {preco_novo:.2f}")
def main():
    venda_mensal, preco_atual = ler_dados()
    preco_novo = calcular_preco_novo(venda_mensal, preco_atual)
    mostrar_resultado(preco_atual, preco_novo)
main ()