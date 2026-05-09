from time import sleep

usuarios = []


def acessar_conta() -> None:
    """Método que permite que o usuário acesse sua conta com seus dados pessoais"""

    if not usuarios:
        print('Nenhum usuário cadastrado!')
        sleep(2)
        return

    while True:

        email: str = input('Informe seu e-mail: ').strip()

        usuario_encontrado = None

        for usuario in usuarios:
            if usuario.email == email:
                usuario_encontrado = usuario
                break

        if usuario_encontrado is None:
            print('E-mail não encontrado!')
            sleep(2)
            continue

        senha: str = input('Informe sua senha: ').strip()

        if usuario_encontrado.senha == senha:
            print(f'Seja bem-vindo(a), {usuario_encontrado.name}!')
            sleep(2)
            return

        else:
            print('Senha incorreta!')
            sleep(2)
