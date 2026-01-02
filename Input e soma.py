nome = input ("Qual seu nome?")
idade = input ("Qual sua idade?")
peso = input ("Qual seu peso")
print (nome, idade, peso)
#Esse cod interage com perguntas# 
"""
Tambem posso comentar com aspas triplas
em bloco
"""

nome = input ("Qual seu nome?")
print ("Olá", nome, "! Prazer em te conhecer!")
#Interação com resposta + texto

dia = input ("Dia de nascimento?")
mes = input ("Mês de nascimento?")
ano = input ("Ano de nascimento?")
print ("Você nasceu no dia",  dia, "de",
mes, "de", ano)
#Dá para quebrar o paragrafo

#Para que o código some os valores de forma 
#simples, você precisa "envolver" o input 
#com a função int() (para números inteiros) ou
#float() (para números com casas decimais).
#primeironº = input ("Digite primeiro nº")
#segundonº = input ("Digite segundo nº")
#print ("A soma é", primeironº + segundonº)
#Usamos int() para transformar o texto do 
#input em número inteiro
n1 = int(input("Digite o primeiro nº: "))
n2 = int(input("Digite o segundo nº: "))
print("A soma é:", n1 + n2)
#ou com numero decimal mas sempre com PONTO
n1 = float(input("Digite um número: "))
n2 = float(input("Digite outro: "))
print("A soma total é:", n1 + n2)



