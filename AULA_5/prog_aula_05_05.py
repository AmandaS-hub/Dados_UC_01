#Faça um programa que receba do usuário o nome e a idade de 10 pessoas. Ao final mostre a soma e a média das idades.
#Utilizando a estrutura do programa anterior, identifique a idade da pessoa mais velha.
#DESAFIO mostrar IDADE E NOME DA PESSOA MAIS VELHA + IDADE E NOME DA PESSOA MAIS NOVA 

#Entrada
soma=0
maior=0
menor=500 #assumir a idade com um valor absurdo

#Processamento
for i in range(3):
     nome=input('Informe seu nome: ')
     idade=int(input('Informe a sua idade: '))
     if idade > maior:
          maior = idade
          nome_maior=nome #guarda o nome da pessoa mais velha
     if idade < menor:
          menor = idade
          nome_menor=nome
     soma=soma+idade
     
#Saída
media=soma/(i+1)
print(f'Soma das idades: {soma}')
print(f'Média das idades: {media:.1f} anos')
print(f'Sr(a) {nome_maior} você é a pessoa mais velha com a idade {maior} anos')
print(f'Sr(a) {nome_menor} você é a pessoa mais nova com a idade {menor} anos')
