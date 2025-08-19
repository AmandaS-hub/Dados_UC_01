#Escreva um programa que, dado 5 números inteiros calcule a soma deles e apresente o resultado ao final.
#Usar estrutura de repetição que colete informações e vá guardando. Fazer um acumulador


#Entrada de dados
soma=0

#Processamento 
for i in range(5):
    num=int(input('Informe o número: '))
    soma=soma+num

#Saída
print(f'O resultado da soma é {soma}')