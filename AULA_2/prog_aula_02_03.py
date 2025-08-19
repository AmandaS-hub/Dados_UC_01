#Escreva um programa que leia um valor inteiro e apresente os resultados do quadrado e do cubo do valor lido.

#Entrada de dados 
num=int(input('informe um valor inteiro: '))

#Processamento dos dados 
quad=num**2
cubo=num**3

#Saída dos dados
print(f'O quadrado do número {num} é {quad}. ')
print(f'O cubo do nº {num} é {cubo}. ')

#F string : cria uma máscara para exibir mensagens. Inserir F antes da mensagem e {}para variável 
#add a breakpoint(ponto vermelho ao lado dos número): executa o código até essa parte