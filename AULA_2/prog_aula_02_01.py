#Faça um programa que obtenha o valor para a variável HT (horas trabalhadas no mês), obtenha o valor para a variável VH (valor hora trabalhada), obtenha o valor para a variável PD (percentual de desconto) e calcule o salário bruto => SB = HT * VH, mais o total de desconto => TD = (PD/100)*SB e o salário líquido => SL = SB – TD.Apresentando ao final o Salário Liquido.

#Entrada dos dados
print('Programa que calcula o salário líquido com base nas horas trabalhadas, percentual de desconto e salário bruto')
HT=float(input('Informe as horas trabalhadas no mês: '))
VH=float(input('Informe o valor da hora trabalhada: '))
PD=float(input('Informe o percentual de desconto: '))

#Processamento dos dados
SB=HT*VH
TD=(PD/100)*SB
SL=SB-TD

#Saída dos dados
print ('O salário líquido é R$' ,SL)