#Criandoo e manipulando uma lista [] usa colchetes
#1º elemento sempre está na posição zero

num=[10,20,30,40,80,200]
print(num)           #mostrar todos os valores
print(sum(num))      #soma lista
print (max(num))     #trazer o maior valor da lista, que não precisa está em ordem
print(min(num))      #trazer o menor valor da lista
print(len(num))      #Determina quantos elemento têm na lista
print(f' A média dos valores é {(sum(num)/len(num)):.2f}')  #():.2f colocar parênteses + a quantidade de nº decimais


#Lista é temporária. Guarda enquanto está executando o código

#UTILIZAÇÕESS 
# append(elemento): Adiciona um elemento ao final da lista.
# insert(índice, elemento): Insere um elemento em uma posição específica.
# remove(elemento): Remove a primeira ocorrência de um elemento.
# pop(índice): Remove e retorna o elemento em uma posição específica.
# len(lista): Retorna o número de elementos na lista.
# index(elemento): Retorna o índice da primeira ocorrência de um elemento.
# sort(): Ordena a lista em ordem crescente.
# reverse(): Inverte a ordem dos elementos da lista.
# extend(iterable): Adiciona os elementos de um iterável ao final da lista.
# copy(): Cria uma cópia superficial da lista

- lista_vazia = []
- lista_inteiros = [2, 4, 6, 8, 10]
- lista_reais = [9.0, 10.0, 8.5, 7.8]
- lista_frutas = ["abacaxi", "pera", "uva", "abacate"]