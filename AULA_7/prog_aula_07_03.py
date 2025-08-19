# Faça um programa que receba do usuário um vetor com 10 posições. Em seguida deverá ser impresso o maior e o menor elemento do vetor.

#Coleta de dados
valores=[]
for i in range(10):
    valores.append(input('Informe o valor: '))
print (f' O maior valor da lista é {max(valores)}')
print(f' O menor valor da lista é {min(valores)}')



#-----------------///------------------
#OUTRA FORMA DE FAZER JÁ COM OS DADOS:
num=[1,5,4,8,9,10,24,23,50,21]
print(f'O maior valor encontrado foi {max(valores)}')
print(f' O menor valor da lista é {min(valores)}')
