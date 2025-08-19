#Escreva um programa que informa se o usuário é maior ou menor de idade

#Entrada de dados 
nome=input('Informe seu nome: ')
idade=int(input('Informe sua idade: '))

#Saída dos dados
if idade>=65:
    print(f' Sr(a) {nome} você pertence a Terceira Idade ')
elif idade>=18:
    print(f'Sr(a){nome}, você é Maior de Idade')
else:
    print(f'Sr(a){nome}, você é Menor de Idade')