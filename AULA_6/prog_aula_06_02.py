#Utilizando apenas o conceito de repetição, faça um programa para ler 2 valores e se o segundo valor informado for ZERO, deve ser lido um novo valor, pois o segundo valor não pode ser igual a zero. Ao final imprimir o resultado da divisão do primeiro valor pelo segundo valor


#Entrada
n1 = float(input(f'Informe o 1º valor: '))
while True:
    n2=float(input(f'Informe o 2º valor: '))
    if n2!=0:
        print(f' O resultado da divisão foi {n1/n2}')
        break 
    else:
        print('Informe um segundo valor diferente de zero: ')
             
  

 #if n1 >=1 and n2!=0: teria que fazer 2 ifs para não ter confusão se o erro é no 1º ou no segundo. Valor menor que 1 ou 2º = 0?
      

