#   Metodos
gameName = 'Fifa 23'
gameDescription = """
Fifa é um jogo de, futebol desenvolvido pela EA Sports
e que possibilita jogar,  localmente ou online
"""

print(gameName.upper()) #   Retorna string em maiúsculo.
print(gameName.lower()) #   Retorna a string em minúsculo.
print(gameName.capitalize())    #   Apenas a primeira letra em maiúsculo.
print(gameName.title()) #   Apenas primeira letra de cada palavra em maiúsculo.
print(gameName.center(20, '-'))    #    Retorna uma string de forma centralizada
print(gameName.find('a')) # Retorna a posição de um determinado caracter.
print(gameDescription.count('a')) # Conta caracteres.
print(gameDescription.find('g'))    #   Conta caracteres.
print(gameDescription.replace("Fifa", "Pes"))   #   Substituição
print(gameDescription.split(','))   #   Quebra uma string por