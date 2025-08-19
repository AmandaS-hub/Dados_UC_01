#Escreva um programa que, dados 3 números inteiros (n1, n2 e n3), diga qual deles é maior

#Entrada
n1=int(input('Informe o 1º número: '))
n2=int(input('Informe o 2º número: '))
n3=int(input('Informe o 3º número: '))

#Saída de dados
if n1>n2 and n1>n3:
    print(f'O número{n1} é o maior valor')
else:
    if n2>n1 and n2>n3:
        print(f'O número{n2} é o maior valor')
    else:
        if n3>n1 and n3 >n2:
            print(f'O número {n3} é o maior valor')
        else:
            print('Verifique os valores informados')

