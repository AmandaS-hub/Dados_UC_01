#Criando ESTRUTURAS DE REPETIÇÃO INFINITAS

print('Usando o comando WHILE')
resp='S'

while resp.upper()=='S':
    nome=input('Informe seu nome: ')
    resp=input('Deseja informar outro nome (S/N)? ')
print('FIM DA EXECUÇÃO')


#while <condição>