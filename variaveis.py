#variáveis em python é um local reservado na memoria para armazenar dados temporarios.
#basta dar nome a variavel e dar um valor para ela. o igual é um operador de atribuicao.

media = 0
n1 = n2 = n3 = n4 = 0.0
nome, idade = 'Renato', 47
estado = True

#funcao type(). retorna tipos primitivos
print(type(media)) #int
print(type(n2))  #float
print(type(nome))  #str
print(type(idade))  #int
print(type(estado))  #boll
print(type(1+2j))  #complex #sem declarar. direto na funcao


#funcao isinstance(). retorna valor verdadeiro ou falso se for de um tipo q especifiquei

a=10
b='sol' #texto strg sempre aspas
print(isinstance(a, int))  #retorna: true
a = 40
print(30//5) #2 barra // divide inteiro. igmora .0000
#ou
print(int(30/5)) #usando int
#que tal arredpndar???
print(round(75/4))

''''Operação,Operador,Resultado (Exemplo),Tipo
Divisão Comum,/,2.1276...,float
Divisão Inteira,//,2,int
Resto da Divisão,%,6,int

# Pedindo um número para o usuário
# Usamos int() porque o input sempre recebe o texto (str)
'''''

numero = int(input("Digite um número: "))

if numero % 2 == 0:
    print(f"O número {numero} é PAR!")
else:
    print(f"O número {numero} é ÍMPAR!")












