# --- Dia 2: Fazenda Trovejante ---
#
# Você pega o trem até sua primeira parada: uma grande fazenda cercada
# por campos. Os Elfos explicam que você não está ali por nada que a
# fazenda cultiva. Aparentemente, essa fazenda também coleta trovões
# das tempestades que passam por ela. Isso explica as caixas
# surpreendentemente barulhentas que estão sendo carregadas no trem.
#
# Na tentativa de se afastar do barulho, você decide caminhar e
# explorar a fazenda. Depois de alguns minutos, encontra alguns
# Elfos mexendo em um robô de aparência interessante.
#
# Após uma breve conversa, você descobre que a função do robô é
# seguir uma longa sequência de pontos de referência coloridos,
# regando, fertilizando e removendo ervas daninhas automaticamente
# enquanto se desloca.
#
# Os Elfos estão tentando descobrir qual distância o programa
# atual do robô fará com que ele percorra.
#
# Os pontos de referência aparecem em um padrão repetitivo
# de seis cores:
#
# Vermelho (r - red)
# Laranja  (o - orange)
# Amarelo  (y - yellow)
# Verde    (g - green)
# Azul     (b - blue)
# Violeta  (v - violet)
#
# O robô começa em um ponto de referência vermelho.
# Portanto, os primeiros pontos são assim:
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv...
#
# O robô possui um programa (a entrada do seu desafio) que informa
# para qual cor de ponto de referência ele deve ir em seguida.
#
# O robô sempre vai até o próximo ponto da cor indicada.
#
# Assim, se o robô estivesse em um ponto vermelho, uma instrução
# 'o' faria com que ele percorresse uma distância de 1
# (até o ponto imediatamente à sua frente).
#
# Uma instrução 'r' faria com que ele percorresse uma distância
# de 6 antes de encontrar o próximo ponto vermelho.
#
# Por exemplo, utilizando '^' para marcar a posição atual do robô,
# suponha que ele tenha um programa 'obbvb':
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
# ^ posição inicial do robô
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#  ^ percorre 1 até o próximo ponto laranja
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#     ^ percorre 3 até o próximo ponto azul
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#           ^ percorre 6 até o próximo ponto azul
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#            ^ percorre 1 até o próximo ponto violeta
#
# roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
#                 ^ percorre 5 até o próximo ponto azul
#
# Após executar essas instruções, o robô terá percorrido
# uma distância total de 16.
#
# Aqui estão mais alguns exemplos:
#
# Programa 'roygbv': distância total de 11.
# Programa 'vbgyor': distância total de 30.
# Programa 'vvvvvv': distância total de 35.
#
# Entretanto, o programa real do robô é muito mais longo.
#
# DESAFIO:
# Começando em um ponto de referência vermelho, qual distância
# o robô percorrerá ao executar o programa?
#
# Entrada:
# https://adventofcode.com/2026/day/2/input

# roygbv




SequenciaCores = ['r', 'o', 'y', 'g', 'b', 'v']
with open("02input.txt", "r") as arquivo:
    input = list(arquivo.read().strip())


print(input)


corAtual = 'r'
distanciaTotal = 0
for i in range(len(input)):

    proximaCor = input[i]
    
        
    posicaoAtual = SequenciaCores.index(corAtual) #0
    posicaoProxima = SequenciaCores.index(proximaCor) #5
    
    if posicaoAtual < posicaoProxima:
        distanciaTotal += posicaoProxima - posicaoAtual
        
    elif posicaoAtual > posicaoProxima:
        distanciaTotal += 6 - posicaoAtual + posicaoProxima
        
    else:
        distanciaTotal += 6

    
    
    corAtual = proximaCor 


print (distanciaTotal)