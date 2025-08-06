#simular sistema de login con senha de 1234


user= input("Digite seu nome de usuario: ")
while True:
    try:
        senha = int(input("Digite a senha: "))
        if senha != 1234:
            print("Senha incorreta... Tente novamente.")
            
        elif senha == 1234:
            print(f"Bem-vindo(a) de novo, {user}!")
            break
    except:
        print("Error, senha de só numeros...")