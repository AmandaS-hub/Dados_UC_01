#2- O Departamento Estadual de Meteorologia solicitou o desenvolvimento de um programa que leia um conjunto indeterminado de temperaturas, ao final informe a menor e a maior temperatura, bem como a média delas.

#Coleta de dados
temp=[25, 27.5,-1,30,-5,35,38.4,22,18.7,0]

print(f'A maior temperatura registrada  foi {max(temp)}° Celsius')
print(f'A menor temperatura registrada foi {min(temp)}° Celsius')
print(f'A média dos valores é {(sum(temp)/len(temp)):.1f}° Celsius') 
