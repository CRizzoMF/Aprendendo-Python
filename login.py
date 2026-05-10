usuario = input("Digite seu nome de usuário: ")

senha = input("Digite sua senha: ")

usuarioCorreto = "admin"

senhaCorreta = "python123"

tentativas = 1

while usuario != usuarioCorreto or senha != senhaCorreta:
    print ("Usuário ou senha incorretos!")
    tentativas += 1

    if tentativas <4:
        usuario = input("Digite seu nome de usuário: ")
        senha = input("Digite sua senha: ")

    if tentativas >=4:
        print("Você excedeu o número de tentativas, conta bloqueada!")
        break
    
if usuario == usuarioCorreto and senha == senhaCorreta:
    print ("Login realizado com sucesso!")