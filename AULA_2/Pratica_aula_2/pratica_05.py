#Elaborar um programa que leia dois valores numéricos reais desconhecidos representados pelas variáveis A e B. Calcular e apresentar os resultados das quatro operações aritméticas básicas (soma, subtração, divisão e multiplicação)

#Entrada de dados
a=float(input('Insira o valor de A: '))
b=float(input('Insira o valor de B: '))

#Processamento
soma=a+b
subtração=a-b
divisão=a/b
multiplicação=a*b

#Saída de dados 
print(f'A soma de {a} e {b} é {a+b}')
print(f'A subtração de {a} e {b} é {a-b}')
print(f'A divisão de {a} e {b} é {a/b}')
print(f'A multiplicação de {a} e {b} é {a*b}')

#Com o f string eu consigo fazer o cálculo já na saída dos dados (desde que seja para calciular e exibir)