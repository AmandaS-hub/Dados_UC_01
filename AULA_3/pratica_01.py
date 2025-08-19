#Escreva um programa que, dados 2 números inteiros (n1 e n2), diga se eles são iguais ou diferentes

#Entrada de dados 
n1=int(input('Informe o 1º valor: '))
n2=int(input('Informe o 2º valor: '))

#Saída de dados
if n1==n2:
    print(f'Os valores {n1} e {n2} são IGUAIS')
else:
    print(f'Os valores {n1} e {n2} são DIFERENTES')


#Utilizando a estrutura do programa anterior, some os dois valores se forem diferentes e multiplique-os se forem iguais.

#Saída de dados
if n1==n2:
    print(f'Os valores {n1} e {n2} são IGUAIS,portanto {n1*n2}')
else:
    print(f'Os valores {n1} e {n2} são DIFERENTES, portanto {n1+n2}')