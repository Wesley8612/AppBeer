from AppBeerPy.main import mostrar_listagem
from AppBeerPy.models.user import User
from AppBeerPy.models.beer import Beer
from AppBeerPy.services.beer_service import BeerService
from time import sleep
from AppBeerPy.utils.validators import (
    email_valido,
    senha_valida,
    confirmar_entrada,
    autenticar,
    data_nascimento_valida
)
from datetime import date



LOGO: str = ' AppBeer '
usuarios = []


def main_usuario():
    usuario = User(
        'Wesley',
        'wesley-123@hotmail.com',
        '123456',
        date(1999, 5, 20),
        'M'
    )

    beer_service = BeerService()

    menu_usuario(usuario, beer_service)

def menu_usuario(usuario, beer_service: BeerService) -> None:
    while True:
        print(f'{LOGO:=^31}')
        print('=' * 31)
        print('O que deseja fazer? ')
        print('1 - Avaliar Cerveja')
        print('2 - Mostrar avaliações')
        print('3 - Listagem de cervejas cadastradas')
        print('4 - Criar conta')
        print('5 - Acessar conta')
        print('6 - Sair ')
        print('Selecione uma opção: ')

        try:
            opcao: int = int(input())

            if opcao == 1:
                usuario.avaliar_cerveja(
                    beer_service.listar(),
                    mostrar_listagem
                )

            elif opcao == 2:
                usuario.listar_avaliacoes(
                    beer_service.listar()
                )

            elif opcao == 3:
                mostrar_listagem(
                    beer_service.listar()
                )

            elif opcao == 4:
                criar_conta()

            elif opcao == 5:
                acessar_conta()

            elif opcao == 6:
                print('Obrigado por usar o AppBeer!')
                sleep(1)
                exit(0)

            else:
                print('Opção inválida! Tente novamente.')
                sleep(1)

        except ValueError:
            print('Opção inválida! Digite um número.')
            sleep(1)

def autenticar_usuario(email, senha):
    """Função que recebe o email e senha do usuário e confere na lista(por enquanto) se 
    os dados existem"""
    email_existe = False
    senha_correta = False

    for usuario in usuarios:
        if usuario.email == email:
            email_existe = True
            if usuario.senha == senha:
                senha_correta = True
            break
    
    if not email_existe:
        print('Email não encontrado!')
        sleep(2)
    elif not senha_correta:
        print('Senha incorreta!')
        sleep(2)
    
    return email_existe and senha_correta

def criar_conta():
    """Método de criação de conta para o usuário, colentando informações como:
    - Nome
    - e-mail
    - senha
    - data de nascimento
    - gênero
    """
    generos = {1:'Masculino', 2: 'Feminino', 3: 'Prefiro não informar'}
    print(f'{LOGO:=^31}')
    print('     Criando sua conta')
    print('=' * 31)
    
    
    while True:
        nome: str = input('Digite seu nome: ').strip()
        if nome == '':
            print('Este campo é obrigatório!')
            continue
        else:
            print('Aguarde...')
            sleep(1)
            break

    while True:
        email: str = input('Digite seu e-mail:')
        if email_valido(email):
            print('Aguarde...')
            sleep(1)
            break
        else:
            print('Digite um e-mail válido!')

    while True:
        senha: str = input('Digite um senha: ')
        if senha_valida(senha):
            print('Aguarde...')
            sleep(1)
            break
        else:
            print('Senha inválida!')
            print('A senha deve ter:' \
            '- no mínimo 8 caracteres;\n' \
            '- pelo menos uma letra maiúscula;\n' \
            '- pelo menos um caractere especial;\n' \
            '- pelo menos um número.')
            sleep(3)
    
    while True:
        data_nascimento: date = input('Digite a data de nascimento: (DD/MM/AAAA)')
        if data_nascimento_valida(data_nascimento):
            print('Aguarde...')
            sleep(1)
            break
        else:
            print('Digite uma data de nascimento válida! Ela deve ser: (Dia/Mês/Ano Completo), com valores válidos!')

    print('Gênero')
    print('[1] - Masculino')
    print('[2] - Feminino')
    print('[3] - Prefiro não informar')

    while True:
        genero: int = int(input('Escolha uma das opções: '))
        if genero not in generos:
            print("Opção inválida! Por favor, digite um número correspondente as opções.")
        else:
            genero = generos[genero]
            break
        
    novo_usuario: User = User(nome=nome, email=email, senha=senha, data_nascimento=data_nascimento, genero=genero)
    usuarios.append(novo_usuario)
    print(f'\nConta criado com sucesso para {nome}!')

def acessar_conta():
    """Método que permite que o usuário acesse sua conta com seus dados pessoais"""
    while True:
        email: str = input('Informe seu e-mail: ')
        for usuario in usuarios:
            if usuario.email == email:
                senha: str = input('Informe sua senha: ')
                if usuario.senha == senha:
                    return usuario.nome
                else:
                    print('Senha inválida!')
                    sleep(2)
            else:
                print('E-mail não encontrado!')
                sleep(2)



if __name__ == '__main__':
    main_usuario()
