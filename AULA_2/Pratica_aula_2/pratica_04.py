#Elaborar um programa que apresente o valor da conversão em real (R$) de um valor lido em dólar (US$). O programa deve solicitar o valor da cotação do dólar;

#Entrada de dados
cotacao=float(input('Insira a cotação do dolar:US$ '))
dolar=float(input('Insira o valor em dólar: '))

#Processamento
real= dolar*cotacao

#Saída de dados 
print(f'O valor de U$ {dolar} convertido para real é R$ {real}')