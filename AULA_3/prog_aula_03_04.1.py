  #Detalhar o motivo de cada um não poder doar, precisa detalhar criando um IF para cada condição

#entrada 

idade=int(input('Informe a sua idade: '))
peso=float(input('Informe o peso: '))
sono=int(input('Informe a quantidade de horas dormidas: '))

#Saída dos dados
if(idade >=16 and idade <= 69):
    if(peso>=50):
        if(sono>=6):
            print('Você está APTO a doar')
        else:
            print('Infelizmente você está INAPTO para doar porque não dormiu o suficiente')
    else:
        print('Infelizmente você está INAPTO para doar porque não possui peso suficiente')
else:
    print('Infelizmente você está INAPTO para doar porque não possui idade suficiente')