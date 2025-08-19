#Foi realizada uma pesquisa de algumas características físicas da população de uma certa região, a qual coletaram os seguintes dados referentes a cada habitante para serem analisados: sexo (masculino e feminino)///cor dos olhos (azuis, verdes ou castanhos)///cor dos cabelos (louros, castanhos, pretos)/// idade
#Faça um programa que determine e escreva:
# a maior idade dos habitantes;///a quantidade de indivíduos do sexo feminino cuja idade está entre 18 e 35 anos, inclusive; a quantidade de indivíduos que tenham olhos verdes e cabelos louros

#Coleta de dados
maior_idade = 0
mulher_18_a_35 = 0
olhos_verdes_e_louros = 0
i=0

for i in range(3):
    sexo = input('Informe o Sexo: M- Masculino e F-Feminino): ').upper()
    idade = int(input('Informe a idade: '))
    if idade > maior_idade:
        maior_idade = idade

    if sexo == 'F' and 18 <= idade <= 35:
        mulher_18_a_35 += 1

    #  Olho azul + cabelo castanho
    olho = input('Informe a cor dos olhos (azul, verde ou castanho): ')
    cabelo = input('Informe a cor do cabelo (louro, castanho ou preto): ')

    if olho == 'verde' and cabelo == 'louro':
        olhos_verdes_e_louros += 1

print(f'A maior idade dos habitantes é: {maior_idade}')
print(f'O número de mulheres entre 18 e 35 anos: {mulher_18_a_35}')
print(f'O número de pessoas com olhos verdes e cabelos louros é: {olhos_verdes_e_louros}')