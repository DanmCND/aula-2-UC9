'''
Seu desafio é receber o valor do IMC pelo usuário e imprimir a classificação correta:
 
Faixa de IMC	  Classificação
Abaixo de 18.5	 Abaixo do peso
De 18.5 até 24.9    Peso normal
De 25 até 29.9	  Sobrepeso
De 30 até 39.9	  Obesidade
Acima de 40	     Obesidade grave
'''

#Algoritimo para medir IMC
#Entrada de informaçães
peso = float(input("Seu IMC:"))

if peso <= 18.5:
    print("Abaixo do peso!")
elif peso <= 24.9:
    print("Peso normal!")
elif peso <= 29.9:
    print("Sobrepeso!")
elif peso <= 30.9:
    print("Obesidade!")
else:
    print("Obesidade grave!")
