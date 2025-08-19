#Faça um programa que solicite o salário bruto de um funcionário para calcular o seu salário líquido, sabendo que são descontados 11% para o Imposto de Renda, 8% para o INSS e 5% para o sindicato.

#Entrada dos dados
print('Programa que calcula o salário líquido com base no percentual de desconto e salário bruto')
descontos= 24

#Processamento dos dados
SB=float(input('Informe seu salário bruto: '))
TD=(descontos/100)*SB
SL=SB-TD

#Saída dos dados
print (f'O salário líquido é R$ {SL}')
print(f'O total de descontos é R$ {TD}')
