#   Gerando Substrings a partir de uma String

gameName = 'Fifa 23'
gameDescription = '''
Fifa 23 é um jogo de futebol desenvolvido pela EA Sports
e que possibilita jogar localmente ou  online
'''

#   string[inicio:fim] - Índice começa na posição 0 | Índice final -1

#   1 - Primeiro Exemplo: Busque toda a String a partir da primeira posição.
print(gameName[0:])

#   2 - Segundo Exemplo: Busque toda String até a última posição.
print(gameName[:7])

#   3 - Terçeiro Exemplo: Busque toda a String da terçeira até a última posição.
print(gameName[2:])


'''
string[inicio:fim] - Índice começa na posição 0 | Índice final -1
Passo - determina o incremento. Por padrão esse número é o 1.
'''

#   4 - Busque toda a string de 2 em 2 caracteres.
print(gameName[::2])

#   5 - Busque toda string nos índices ímpares
print(gameName[1::2])

#   6 - inverter uma String
print(gameName[::-1])
