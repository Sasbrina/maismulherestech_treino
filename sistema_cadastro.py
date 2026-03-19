# coletando dados 
nome =  input(" Digite o seu nome ")
idade = int(input(" Digite sua idade "))
altura = float(input(" Digite sua altura"))
ano_atual = int(input(" Digite o ano em que estamos"))

# mensagem de boas vindas e venod se deu tudo certo com a coleta de dados 
print(" Olá", nome, " Seja bem vinda ao mundo de Python!")
 
 # descobrir o ano em que nasceu e quantos anos tera daqui 5 
ano_de_nascimento = ano_atual - idade
idade_futura = idade + 5 

print(" seu ano de nascimento é ", ano_de_nascimento)
print (" Daqui 5 anos voce terá", idade_futura, "anos")

# contas para saber o dobro da idade e ela ao quadrado
idade_dobro = idade * 2
idade_quadrado =  idade ** 2 

print(idade_dobro)
print(idade_quadrado)

# saber se a pessoa é maior de idade
if idade >= 18:
    print(" Maior de idade")
else:
    print("menor de idade")


# saber se a altura permitida 
if altura >= 1.60:
    print("liberado")
else:
    print(" nao passou")
    