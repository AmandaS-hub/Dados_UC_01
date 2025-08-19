#Faça um programa que calcule a média de um aluno composto por três notas. Ao final mostre o nome do aluno e sua respectiva média

#Entrada de dados 
Nome=input('Insira seu nome: ')
n1=float(input('Insira sua 1ª nota '))
n2=float(input('Insira sua 2ª nota '))
n3=float(input('Insira sua 3ª nota '))


#Processamento
media=(n1+n2+n3)/3

#Saída de dados 
print(f'{Nome}, sua média é {media:.1f}. ')

#INSERIR PARÊNTESES PARA NÃO HAVER ERRO LÓGICO NO CÁLCULO 
#DÍZIMA PERIÓDICA: CORRIGE NA PRÓPRIA VARIÁVEL (:.1F)= 1 PONTO FLUTUANTE 