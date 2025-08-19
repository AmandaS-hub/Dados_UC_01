#Crie um programa que solicite ao usuário dez números inteiros e os armazene em uma lista. Depois exiba a lista completa, assim como o maior e o menor número da lista. Também mostre a soma e a média de todos os números.

#Coleta de dados
num=[]  

for i in range(3):
    num.append(int(input('Informe o valor inteiro: ')))

print (f'Os valores informados são: {num}') 
print(f'O maior valor da lista é: {(max(num))}')
print(f'O menor valor da lista é: {(min(num))}')
print(f' A soma dos valores listados é: {(sum(num))}')
print(f'A média dos valores listados é: {(sum(num)/len(num)):.2f}')