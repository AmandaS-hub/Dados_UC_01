#Criando um programa para armazenar em uma lista o nome e idade de 5 pessoas


#Coleta de dados
nomes=[]
idades=[]
for i in range(3):
    nomes.append(input('Informe o nome: '))
    idades.append(int(input('Informe a idade: ')))
print('LISTAGEM DE USUÁRIOS')
for i in range(5):
    print(f'{nomes[i]} - {idades[i]}')