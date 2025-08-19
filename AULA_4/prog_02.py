#Faça um Programa que peça um número correspondente a um determinado ano e em seguida informe se este ano é ou não bissexto

#Entrada
ano=int(input('Digite o ano: '))

#Saída
if ano % 4==0:
    print(f'O ano de {ano} é bissexto')
else:
    print(f'O ano de {ano} não é bissexto')

#Dividir ano por 4 para saber se é bissexto
#Como precisa saber o resto da divisão  usa-se o símbolo de %