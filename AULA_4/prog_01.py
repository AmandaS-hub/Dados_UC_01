#1- Faça um Programa que pergunte em que turno você estuda. Peça para digitar:M - Matutino ou V - Vespertino ou N - Noturno.Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!" ou "Valor Inválido!", conforme o caso.

#Entrada de dados
nome=input('Informe seu nome: ')
turno=input('Informe seu turno: M - Matutino; V - Vespertino ou N - Noturno:  ')

#Saída dos dados
if turno=='M' or 'm':
   print(f'Sr(a) {nome}, Bom dia!')
else:
    if turno=='V'or 'v':
        print(f' Sr(a) {nome},Boa tarde!')
    else:
        if turno=='N'or 'n':
            print(f' Sr(a) {nome}, Boa noite!')
        else:
            print('Dados do turno incorretos!')


#'M' precisa das aspas pq é string, é uma variável
# (==) significa igual o (=) significa atribuição
#conectivo (or) para aceitar letra maiúscula ou minúscula
#Outra forma de escrever: 

if turno=='M' or 'm':
   print(f'Sr(a) {nome}, Bom dia!')
elif turno=='V'or 'v':
    print(f' Sr(a) {nome},Boa tarde!')
elif turno=='N'or 'n':
    print(f' Sr(a) {nome}, Boa noite!')
else:
    print('Dados do turno incorretos!')