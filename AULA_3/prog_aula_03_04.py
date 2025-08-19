#Faça um programa que pergunte a uma pessoa, a sua idade, o seu peso e quanto dormiu nas últimas 24 h e diga se ela pode doar ou não sangue de acordo com as seguintes condições:• Ter entre 16 e 69 anos.Pesar mais de 50 kg.• Estar descansado (ter dormido pelo menos 6 horas nas últimas 24 horas


#entrada 

idade=int(input('Informe a sua idade: '))
peso=float(input('Informe o peso: '))
sono=int(input('Informe a quantidade de horas dormidas: '))

#Saída de dados
if (idade >=16 and idade <= 69)and (peso>=50) and (sono>=6):
    print('Você está APTO a doar')
else:
    print('Você está INAPTO para doar')

