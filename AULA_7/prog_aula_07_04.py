# Construa um programa que armazene 10 números inteiros em um vetor. Ao final informe quantos números são pares e quantos são ímpares.

#OPÇÃO 1

num=[50,6,80,4,8,100,9,7,200,1]
pares=[]
impares=[]

#Entrada de dados
for i in num:
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)
print(f' Os valores da lista são {[num]}')
print(f'Os números pares são: {pares}')
print(f'Os números ímpares são: {impares}')


#-------------//--------------------//---------------
#OPÇÃO 2

#   Coleta
num=[]
qtd_par=0
qtd_impar=0
for i in range (3):
    num.append(int(input('Informe o valor: ')))
    if num[i]% 2==0:
        qtd_par+=1
    else:
        qtd_impar+=1
print(f'A quantidade de nómeros pares é {qtd_par}. Já a quantidade dnº ímpares é {qtd_impar}')


#---------///-------------//----------------------------------
#OPÇÃO 3


num=[]
par=[]
impar=[]

for i in range (3):
    num.append(int(input('Informe o valor: ')))
    if num[i]% 2==0:
        par.append(num[i])
    else:
        impar.append(num[i])

print(f' A quant. de números pares é {len(par)}')
print(par)
print(f' A quant. de números ímpares é {len(impar)}')
print(impar)




