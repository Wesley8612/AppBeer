from time import sleep
from datetime import date

from AppBeerPy.main import show_beer_list
from AppBeerPy.models.user import User
from AppBeerPy.services.beer_service import BeerService
from AppBeerPy.utils.validators import (
    valid_email,
    valid_password,
    confirm_action,
    authenticate,
    valid_birth_date
)

LOGO: str = ' AppBeer '

users = []


def main_user():
    user = User(
        'Wesley',
        'wesley-123@hotmail.com',
        '123456',
        date(1999, 5, 20),
        'M'
    )

    beer_service = BeerService()

    user_menu(user, beer_service)


def user_menu(user, beer_service: BeerService) -> None:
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
            option: int = int(input())

            if option == 1:
                user.review_beer(
                    beer_service.list(),
                    show_beer_list
                )

            elif option == 2:
                user.list_reviews(
                    beer_service.list()
                )

            elif option == 3:
                show_beer_list(
                    beer_service.list()
                )

            elif option == 4:
                create_account()

            elif option == 5:
                access_account()

            elif option == 6:
                print('Obrigado por usar o AppBeer!')
                sleep(1)
                exit(0)

            else:
                print('Opção inválida! Tente novamente.')
                sleep(1)

        except ValueError:
            print('Opção inválida! Digite um número.')
            sleep(1)


def authenticate_user(email, password):
    """Função que recebe o email e senha do usuário e confere na lista(por enquanto) se
    os dados existem"""
    
    email_exists = False
    correct_password = False

    for user in users:
        if user.email == email:
            email_exists = True

            if user.password == password:
                correct_password = True

            break

    if not email_exists:
        print('Email não encontrado!')
        sleep(2)

    elif not correct_password:
        print('Senha incorreta!')
        sleep(2)

    return email_exists and correct_password


def create_account():
    """Método de criação de conta para o usuário, colentando informações como:
    - Nome
    - e-mail
    - senha
    - data de nascimento
    - gênero
    """

    genders = {
        1: 'Masculino',
        2: 'Feminino',
        3: 'Prefiro não informar'
    }

    print(f'{LOGO:=^31}')
    print('     Criando sua conta')
    print('=' * 31)

    while True:
        name: str = input('Digite seu nome: ').strip()

        if name == '':
            print('Este campo é obrigatório!')
            continue

        print('Aguarde...')
        sleep(1)
        break

    while True:
        email: str = input('Digite seu e-mail: ').strip()

        if valid_email(email):
            print('Aguarde...')
            sleep(1)
            break

        print('Digite um e-mail válido!')

    while True:
        password: str = input('Digite um senha: ').strip()

        if valid_password(password):
            print('Aguarde...')
            sleep(1)
            break

        print('Senha inválida!')
        print(
            'A senha deve ter:'
            '- no mínimo 8 caracteres;\n'
            '- pelo menos uma letra maiúscula;\n'
            '- pelo menos um caractere especial;\n'
            '- pelo menos um número.'
        )

        sleep(3)

    while True:
        birth_date_input: str = input(
            'Digite a data de nascimento: (DD/MM/AAAA)'
        )

        birth_date = valid_birth_date(birth_date_input)

        if birth_date:
            print('Aguarde...')
            sleep(1)
            break

        print(
            'Digite uma data de nascimento válida! '
            'Ela deve ser: (Dia/Mês/Ano Completo), com valores válidos!'
        )

    print('Gênero')
    print('[1] - Masculino')
    print('[2] - Feminino')
    print('[3] - Prefiro não informar')

    while True:
        gender_option: int = int(input('Escolha uma das opções: '))

        if gender_option not in genders:
            print(
                'Opção inválida! '
                'Por favor, digite um número correspondente as opções.'
            )
        else:
            gender = genders[gender_option]
            break

    new_user: User = User(
        name=name,
        email=email,
        password=password,
        birth_date=birth_date,
        gender=gender
    )

    users.append(new_user)

    print(f'\nConta criada com sucesso para {name}!')


def access_account():
    """Método que permite que o usuário acesse sua conta com seus dados pessoais"""

    while True:
        email: str = input('Informe seu e-mail: ').strip()

        found_user = next(
            (user for user in users if user.email == email),
            None
        )

        if found_user is None:
            print('E-mail não encontrado!')
            sleep(2)
            continue

        password: str = input('Informe sua senha: ').strip()

        if found_user.password == password:
            print(f'Bem-vindo(a), {found_user.name}!')
            sleep(1)
            return found_user

        print('Senha inválida!')
        sleep(2)


if __name__ == '__main__':
    main_user()
