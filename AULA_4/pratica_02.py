#4- Faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:"Telefonou para a vítima?""Esteve no local do crime?""Mora perto da vítima?""Devia para a vítima?""Já trabalhou com a vítima?"O programa deve no final emitir uma classificação sobre a participação da pessoa no crime.
# Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", entre 3 e 4 como "Cúmplice" e 5 como "Assassino". Caso contrário, ele será classificado como "Inocente".

# Entrada de dados 

print('Responda as seguintes perguntas com S para SIM e N para NÃO: ') 
p1= input('Telefonou para a vítima? ').strip().upper() 
p2 = input('Esteve no local do crime? ').strip().upper() 
p3 = input('Mora perto da vítima? ').strip().upper() 
p4 = input('Devia para a vítima? ').strip().upper() 
p5 = input('Já trabalhou com a vítima? ').strip().upper() 


# Processamento 
respostas = [p1, p2, p3, p4, p5] 
soma = respostas.count('S') 

# Saída 
if soma == 2: 
    print('Suspeita') 
elif 3 <= soma <= 4: 
    print('Cúmplice') 
elif soma == 5:
    print('Assassina') 
else: 
    print('Inocente') 

    
    
#strip().upper() → Remove espaços extras e transforma a letra para maiúscula, garantindo que "s", "S", " s ", etc. sejam reconhecidos corretamente. 
#respostas.count('S') → Conta quantas vezes a letra 'S' aparece na lista. 

#OUTRA MANEIRA DE FAZER: 
resp = 0
# Entrada dos dados
p1 = input('Telefonou para a vítima?(S/N) ')
p2 = input('Esteve no local do crime?(S/N) ')
p3 = input('Mora perto da vítima?(S/N) ')
p4 = input('Devia para a vítima?(S/N) ')
p5 = input('Já trabalhou com a vítima?(S/N) ')

# Processamento dos dados
if p1.upper() == 'S':
    #resp = resp + 1 
    resp += 1
if p2.upper() == 'S':
    resp += 1
if p3.upper() == 'S':
    resp += 1
if p4.upper() == 'S':
    resp += 1
if p5.upper() == 'S':
    resp += 1

print('resposta ',resp)
# Saída dos dados
if resp == 2:
    print('Você foi classificado(a) como SUSPEITO(A)')
elif resp >= 3 and resp <= 4:
    print('Você foi classificado(a) como CÚMPLICE')
elif resp == 5:
    print('Você foi classificado(a) como ASSASSINO(A)')
else:
    print('Você foi classificado(a) como INOCENTE')