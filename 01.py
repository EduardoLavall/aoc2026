# --- Dia 1: Galpão Empoeirado ---
#
# "Então, sabe como temos enfrentado um clima horrível ultimamente?"
# O chapéu da Elfa quase voa de sua cabeça enquanto ela guia você
# pelas áreas mais afastadas do complexo do Polo Norte.
#
# "Os aviões não conseguem voar há algum tempo, o que significa
# que nossos suprimentos estão ficando bastante escassos.
# Se não conseguirmos novas peças em breve, não teremos tempo
# de fabricar todos os presentes de Natal!"
#
# Ela guia você por uma esquina em direção a um prédio no qual
# você nunca entrou.
#
# "É claro que nem sempre utilizamos aviões."
#
# Você quase tropeça em uma longa peça de metal enquanto ela
# abre lentamente uma porta enferrujada na lateral do prédio.
# Seus olhos levam alguns instantes para se adaptar à escuridão;
# inicialmente, tudo o que consegue enxergar é poeira e teias
# de aranha.
#
# "Isso nos leva ao nosso plano B."
#
# Você finalmente consegue distinguir a grande máquina no
# meio da sala: é um gigantesco trem de Natal!
#
# Os Elfos estão apressadamente limpando, organizando,
# carregando e preparando o trem para uma partida imediata.
#
# A Elfa guia você cuidadosamente através do caos.
#
# "Existe uma antiga rede ferroviária que alcança instalações
# importantes o suficiente nas proximidades para conseguirmos
# o que precisamos, se você for rápido."
#
# Claramente, os Elfos já decidiram que VOCÊ irá nessa missão.
#
# Para salvar o Natal, os Elfos precisam que você retorne
# com os suprimentos necessários até o dia 12 de dezembro.
#
# Colete estrelas resolvendo desafios. Dois desafios serão
# disponibilizados a cada dia; o segundo será desbloqueado
# quando você completar o primeiro.
#
# Cada desafio concede uma estrela. Boa sorte!
#
# Existem apenas mais seis tipos de coisas que os Elfos
# precisam encontrar e carregar no trem antes que ele possa
# partir.
#
# Todas as caixas, tanques, caixotes e recipientes estão
# identificados com o número de ID do tipo de item que contêm.
#
# Os Elfos até encontraram uma lista com o número de ID
# de cada recipiente (a entrada do seu desafio) para que
# você possa consultar.
#
# Infelizmente, embora claramente tenha existido um sistema
# cuidadoso de gerenciamento de estoque aqui, esses registros
# parecem ter sido perdidos.
#
# Portanto, ninguém se lembra do que cada ID realmente significa.
#
# Você se aproxima de um grupo de Elfos que está procurando
# engenhocas, dispositivos e aparelhos.
#
# Eles não tiveram sucesso procurando entre as centenas
# de caixas, mas um dos Elfos parece se lembrar de que
# costumavam ter MUITOS aparelhos, dispositivos e engenhocas.
#
# Talvez exista uma maneira mais rápida de encontrar o que
# eles estão procurando: identificar os três IDs mais
# frequentes da lista.
#
# Por exemplo:
#
# 57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76
#
# Nessa lista, os três IDs mais frequentes são 76, 57 e 43.
#
# Certamente, esses são os IDs dos dispositivos, engenhocas
# e aparelhos!
#
# Multiplicar esses IDs entre si resulta em 186276.
#
# Analise sua lista de IDs.
#
# O que você obtém ao multiplicar entre si os três IDs
# que aparecem com maior frequência?
#
# Para começar, obtenha a entrada do seu desafio:
# https://adventofcode.com/2026/day/1/input
#
# Resposta:
#
# Você também pode compartilhar este desafio.
from collections import Counter

with open("01input.txt", "r") as arquivo:
    ids = [int(x) for x in arquivo.read().splitlines()]
print (ids)
numerosMaisComuns = Counter(ids).most_common(3)
resultado = 1 
for numero in numerosMaisComuns:    
    print(f"ID: {numero[0]}, Frequência: {numero[1]}")
    resultado = numero[0] * resultado
    
print(resultado)


# --- Parte Dois ---
#
# Funcionou perfeitamente! Os Elfos rapidamente localizam
# todas as engenhocas, aparelhos e dispositivos necessários.
#
# Enquanto eles são carregados no trem, você vai ajudar
# os Elfos que procuram os três tipos restantes de itens:
# bugigangas, trecos e parafusos.
#
# Uma das Elfas se lembra vagamente de seu avô reclamando
# que precisava atravessar todo o galpão sempre que
# necessitava de um treco, uma bugiganga ou um parafuso,
# pois sempre havia poucos recipientes de cada tipo.
#
# Desta vez, você precisará identificar os três IDs
# menos frequentes da lista.
#
# Na lista de exemplo anterior, os três IDs menos
# frequentes são 45, 78 e 55.
#
# Multiplicando-os entre si, obtemos 193050.
#
# Analise novamente sua lista de IDs.
#
# O que você obtém ao multiplicar entre si os três IDs
# que aparecem com menor frequência?
#
# Resposta:
#
# Embora não tenha mudado, você ainda pode obter
# a entrada do seu desafio:
# https://adventofcode.com/2026/day/1/input
#
# Você também pode compartilhar este desafio.

#https://docs.python.org/pt-br/3/library/collections.html


numerosMenosComuns = Counter(ids).most_common()
numerosMenosComuns.reverse()
numerosMenosComuns = numerosMenosComuns[0:3]
resultado = 1
print (numerosMenosComuns)
for numero in numerosMenosComuns:
    print(f"ID: {numero[0]}, Frequência: {numero[1]}")
    resultado = numero[0] * resultado

print(resultado)
