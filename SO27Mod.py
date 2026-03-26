#Receba o número de voltas, a extensão do circuito (em metros) e o tempo de duração (em minutos). Calcule e mostre a velocidade média em km/h.
#Declarar.
print ("Exercicio_mod_27")
def ler_dados():
    voltas = int(input("Digite o número de voltas:"))
    extensao_circuito = float(input("Digite o tamanho da extensão do circuito em metros:"))
    tempo_duracao = float(input("Digite o tempo de duração da corrida em minutos:"))
    return voltas, extensao_circuito, tempo_duracao
def calcular_velocidade(voltas, extensao_circuito, tempo_duracao):
    if tempo_duracao <= 0:
        return None
    distacia_total_m = voltas * extensao_circuito
    distancia_total_km = distacia_total_m/1000
    tempo_horas = tempo_duracao/60
    velocidade_media = distancia_total_km/tempo_horas
    return velocidade_media
def mostrar_resultado(velocidade):
    if velocidade is None:
        print ("Não é possível calcular a velocidade média.")
    else:
        print (f"Velocidade média: {velocidade:.2f} km/h")
def main():
    voltas, extensao_circuito, tempo_duracao = ler_dados()
    velocidade = calcular_velocidade(voltas, extensao_circuito, tempo_duracao)
    mostrar_resultado(velocidade)
main ()