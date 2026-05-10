senha = input("Digite sua senha: ")

senhacorreta = "python123"

tentativas = 0

while senha != senhacorreta:
    senha = input("Senha Incorreta, tente novamente: ")
    tentativas += 1

    if senha == senhacorreta:
        print ("Acesso autorizado!")
        break

    if tentativas == 2:
        print ("Você digitou a senha incorretamente 3 vezes, conta bloqueada!")
        break