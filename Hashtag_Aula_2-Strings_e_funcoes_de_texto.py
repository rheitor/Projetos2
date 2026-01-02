# O .format chama as variáveis que são as chaves
# # # O f antes do texto diz q será texto formatado. Forma mais comum de se ver.

faturamento = 1000
custo = 700
lucro = faturamento - custo

print("O lucro da empresa foi:",lucro)

print("Faturamento:{}, Custo:{}, Lucro:{}" .format(faturamento,custo,lucro))

print(f"Faturamento:{faturamento}, Custo:{custo}, Lucro:{lucro}")


#Buscando @ ou editando texto para maiuscula minuscula

# Declarei a variavel antes do print
email_cliente = "qualquercoisa@gmail.com"
print(email_cliente)


# Upper mas primeiro declarei a variavel antes do print
email_cliente = email_cliente.upper()
print(email_cliente)

# Lower mas primeiro declarei a variavel antes do print
email_cliente = email_cliente.lower()
print(email_cliente)

#Achar @
email_cliente = "qualquercoisa@gmail.com"
print(email_cliente.find("r")) # -1 quando nao encontra nada. #Ele encontrou o "r" na posição 7.

#tamanho do texto
print(len(email_cliente))

#pegar o caracter
email_cliente = "qualquercoisa@gmail.com"
print(email_cliente[13])

print(email_cliente[-1]) #Da direita pra esquerda

print(email_cliente[:13]) #: significa ATE
print(email_cliente[1:13]) #: Intervalo


#trocar pedaço do texto
novo_email = email_cliente.replace("gmail.com", "hotmail.com")
print(novo_email)

#Nomes de pessoas
nome = "joao lira"
print(nome.capitalize()) #Primeira letra maiuscula
print(nome.title())  #Primeira letra de cada palavra maiuscula


# Pegar o servidor do email
email_cliente = "lira@gmail.com"
posicao_arroba = email_cliente.find("@") +1 #se nao quer o @
servidor = email_cliente[posicao_arroba:] #defini que o servidor é do @ em diante
print(servidor)


#pegar o 1º nome
posicao_espaco = nome.find(" ")
primeiro_nome = nome[:posicao_espaco]
print(primeiro_nome)


#pegar o sobre nome
sobre_nome = nome[posicao_espaco:]
print(sobre_nome)

#casos especiais - formatações numericas em texto
faturamento = 1200
custo = 700
lucro = faturamento - custo
#margem_lucro = lucro / faturamento #Essa versao dá resultado decimal longo. Usar Round para dominuir casa decimal.
margem_lucro = round(margem_lucro, 2)

print(f"Faturamento:R${faturamento:.2f}, Custo:R${custo:.2f}, Lucro:R${lucro:.2f}, margem_lucro:{margem_lucro:.0%}") #.0% significa que quero resultado em % com ZERO casa decimal. Posso usar :.2f em número que significa :(antes) .(casa decimal)2(sao duas) e f(float pois e numero)


