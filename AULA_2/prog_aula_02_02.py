#Variável Auxiliar= Armazenamento TEMPORÁRIO!
#Escreva um programa que, leia dois valores para as variáveis A e B e efetue a troca dos valores de forma que a variável A passe a possuir o valor da variável B e a variável B passe a possuir o valor da variável A.Apresente os valores trocados

#Entrada dos dados 
a=int(input('Informe um valor para a variável A: '))
b=int(input('Informe um valor para a variável B: '))

#Processamento dos dados
aux=a
a=b
b=aux

#Sáda dos dados 
print('O valor da variável A é: ',a)
print('O valor da variável B é: ',b)


#Exemplo prático: Variação/Cotação do dólar no início e fim do dia. Quero saber quanto variou, então guardo na variável o valor do início do dia. print(a-b)
