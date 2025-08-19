#Faça um programa que leia uma temperatura em graus Celsius e apresente-a convertida e graus Fahrenheit. A fórmula de conversão é: F = (9 * C + 160) / 5, na qual F é a temperatura em Fahrenheit e C é a temperatura em Celsius

#Entrada de dados 
Celsius=float(input('Insira a temperatura em °C: '))

#Processamento
F =(9 * Celsius + 160)/5

#Saída de dados 
print(f'A temperatura em Fahrenheit é {F}°F. ')