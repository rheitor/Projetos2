#Exercício 04
#Mostre um programa que leia algo pelo teclado e mostre na tela
#o seu tipo primitivo e todas as infos possiveis sobre ele.


a = input("Digite Algo:",)
print("O tipo primitivo dsse valor é:  ", type(a))
print("Só tem espaços? ", a.isspace())
print("Só tem números? ", a.isnumeric())
print("É alfabético? ", a.isalpha())
print("É alfanumerico? " , a.isalnum())
print("Está maiúscula? ", a.isupper())
print("Está minúscula? " , a.islower())
print("Está capitalizada? " , a.istitle())


#Toda função INPUT retorna uma variável STRING
#a.isspace retorna resultado boleano True ou FaLSE
#a.isnumeric e a.isalpha retornam boleano tambem. Há
#diversos outros a.
#a.istitle  é capitalizada: Nem Upper nem lower.

