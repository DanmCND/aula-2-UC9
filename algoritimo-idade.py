'''
Dona Maria precisa de um algoritimo que faça a seguintes decisões:

1.Se a idade for menor que 12, deve mostrar "CRIAÇA"
2.Se a idade for menor que 18, deve mostrar "ADOLESCENTE"
3.Se a idade for menos que 60, deve mostrar "ADULTO"
4.Se a idade não for nehuma dessas condições, deve mostrar "IDOSO"

'''

#Entrada de informaçães
idade = int(input("Sua idade:"))

if idade <= 12:
    print("Criança")
elif idade <= 18:
    print("Adolescente")
elif idade <= 60:
    print("Adulto")
else:
    print("Idoso")
