from time import sleep


usuarios = []

def acessar_conta():
    """Método que permite que o usuário acesse sua conta com seus dados pessoais"""
    while True:
        email: str = input('Informe seu e-mail: ')
        for usuario in usuarios:
            if usuario.email == email:
                break
            else:
                print('E-mail não encontrado!')
                sleep(2)

        senha: str = input('Informe sua senha: ')
        for senha in usuarios:
            if usuario.senha == senha:
                break
            else:
                print('Senha não encontrada!')
                sleep(2)
