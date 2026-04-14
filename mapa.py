"""
1. Calcular o valor da cobrança; feito
2. Saber a quantidade de veículos que estão estacionados por tipo (motocicleta, carro de passeio, camionete); feito
3. Saber o valor total arrecadado até o momento; feito
4. Ter controle da quantidade de veículos estacionados que estão isentos. feito
"""
# variáveis que vão ser atribuídas as contagens.
totalArrecadado = 0
veiculosInsentos = 0

moto = 0
carro = 0
caminhao = 0


# variavel que vai fazer o loop repetir de acordo com a escolha do usuário
continuar = "s"

while continuar == "s":

    # inputs que vão coletar os dados e armazena-los para o código
    veiculo = input("Qual o seu veículo?")
    modelo = input("O seu veiculo é uma moto, carro ou caminhão?")
    entradaHora = int(input("Horário de entrada"))
    entradaMinuto = int(input("Minuto de entrada"))
    saidaHora = int(input("Horário de saída"))
    saidaMinuto = int(input("Minuto de saída"))

    if entradaHora < 8 or saidaHora > 18:
        print("ERROR:horario fora de funcionamento")
        break

# cálculos para conversão do tempo
    totalEntrada = entradaHora * 60 + entradaMinuto
    totalSaida = saidaHora * 60 + saidaMinuto
    totalEmMinuto = (totalSaida - totalEntrada)
    totalHoras = totalEmMinuto // 60
    minutos = totalEmMinuto % 60

# transforma a string em lowerCase para não ter erro no if
    modelo = modelo.lower().replace("ã", "a")
# condição que descobre o tipo do modelo de veículos
    if modelo == "moto":
        moto += 1
    elif modelo == "carro":
        carro += 1
    elif modelo == "caminhao":
        caminhao += 1

# função que calcula a taxa
    def calculaTaxa(totalEmMinuto):
        if totalEmMinuto <= 15:
            return 0
        elif totalEmMinuto <= 60:
            return 1.5
        elif totalEmMinuto > 60:
            sobra = totalEmMinuto - 60
            horaExtra = sobra // 60
            minutoExtra = sobra % 60
        if minutoExtra > 0:
            horaExtra += 1
            return 1.5 + horaExtra * 1

    taxaACobrar = calculaTaxa(totalEmMinuto)
# variável que calcula o total
    totalArrecadado += taxaACobrar

# variavel que calcula os veículos insentos
    if taxaACobrar == 0:
        veiculosInsentos += 1

# input que faz a repetição ou fim do loop
    continuar = input(
        "Você deseja adicionar mais um veículo ao estacionamento? s/n?")

# mostra os dados
if continuar == "n":
    print(
        f"No final do dia teremos: {moto} moto(s), {carro} carro(s), {caminhao} caminhao, {totalArrecadado} reais arrecadados, {veiculosInsentos} veículosInsentos")
