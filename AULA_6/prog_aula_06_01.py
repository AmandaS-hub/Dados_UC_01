#Faça um programa em que o usuário forneça 10 números inteiros compreendidos entre 1 e 100. Ao final mostre a quantidade de números pares e ímpares, assim como o menor e o maior número fornecido.

#Entrada
par = 0   #instancia um valor que vai acumular ou comparar
impar = 0
maior=1  #variável maior e menor (sempre o inverso maior com o menor nº, menor com o maior nº)
menor=100 
n=1

for i in range(5):
    while True:
        num = int(input(f'Informe o {n}º valor inteiro entre 1 e 100: '))
        if num >=1 and num<=100: #vai rodar a repetição até ser um valor válido, quando for válido, sai da repetiçao (break)
            n+=1
            break #se não for válido, PARA + mensagem de erro
        else:
            print('Verifique o valor fornecido')
    if num % 2 == 0:
        par += 1 #cria um acumulador
    else:
        impar += 1

    if num >= maior:
        maior=num
    if num<=menor:
       menor= num
print(f'A quantidade de valores pares é {par}')
print((f'A quantidade de valores ímpares é {impar}'))
print(f'O maior valor fornecido foi {menor}')
print(f'O maior valor fornecido foi {maior}')


#%representa o resto da divisão
#Problema o usuário digitar um valor acima de 100 e menor que 0
#Tratamento de erro