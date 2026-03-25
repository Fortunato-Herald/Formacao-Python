# Concatenando

'''
Jogoteca
'''

name = input('Digite o nome do jogo\n')
yearLauch = int(input('Digite o ano de lançamento do jogo\n'))
gamePrice = float(input('Digite o preço do jogo\n'))
planIncluded = bool(input('Esta incluso no serviço mensal?\n'))


print('###Dados do Jogo###')
print('###################')
print('Nome do Jogo: {} \nAno de Lançamento: {} \nPreço do Jogo: {} \nEsta Incluso no Serviço:'.format(name, yearLauch, gamePrice, planIncluded))

