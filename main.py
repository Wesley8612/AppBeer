import sys
from typing import List
from time import sleep
from datetime import date

from AppBeerPy.models.beer import Beer
from AppBeerPy.models.user import User
from AppBeerPy.models.reviews import Review
from AppBeerPy.services.recommender_system import RecommenderSystem

LOGO: str = ' AppBeer '

beers: List[Beer] = []
users: List[User] = []
reviews: List[Review] = []


# FUNÇÕES DE SIMULAÇÃO DE DADOS

def simulate_initial_data() -> None:
    """ Cria um conjunto de dados para testar a IA. """

    global beers, users, reviews

    try:
        print('Simulando dados iniciais para o Sistema de Recomendação...')

        # Reset de contadores
        Beer.contador = 1
        User.contador = 1

        # ----------------------------------------------------
        # CERVEJAS

        c1 = Beer(
            name='Super-Amarga IPA',
            alcohol_content=7.0,
            volume=473,
            beer_type='Artesanal',
            style='IPA'
        )

        c2 = Beer(
            name='Refrescante Lager',
            alcohol_content=4.5,
            volume=355,
            beer_type='Comum',
            style='Lager'
        )

        c3 = Beer(
            name='Lupulada Session IPA',
            alcohol_content=4.0,
            volume=500,
            beer_type='Artesanal',
            style='IPA'
        )

        c4 = Beer(
            name='Pilsen Leve',
            alcohol_content=4.0,
            volume=355,
            beer_type='Comum',
            style='Lager'
        )

        c5 = Beer(
            name='Stout de Café (Neutro)',
            alcohol_content=6.0,
            volume=330,
            beer_type='Artesanal',
            style='Stout'
        )

        beers.extend([c1, c2, c3, c4, c5])

        # ----------------------------------------------------
        # USUÁRIOS

        u1 = User(
            name='João (Ama IPA)',
            email='joao@a.com',
            password='123',
            birth_date=date(1990, 1, 1),
            gender='M'
        )

        u2 = User(
            name='Maria (Ama Lager)',
            email='maria@a.com',
            password='123',
            birth_date=date(1995, 5, 5),
            gender='F'
        )

        u3 = User(
            name='Novo Usuário (Cold Start)',
            email='novo@a.com',
            password='123',
            birth_date=date(2000, 1, 1),
            gender='O'
        )

        users.extend([u1, u2, u3])

        # ----------------------------------------------------
        # AVALIAÇÕES

        reviews.append(
            Review(
                user_id=u1.id,
                beer_id=c1.id,
                rating=5,
                comment='Melhor IPA!'
            )
        )

        reviews.append(
            Review(
                user_id=u1.id,
                beer_id=c3.id,
                rating=4,
                comment='Boa, mas suave.'
            )
        )

        reviews.append(
            Review(
                user_id=u1.id,
                beer_id=c2.id,
                rating=1,
                comment='Muito leve, não gostei.'
            )
        )

        reviews.append(
            Review(
                user_id=u2.id,
                beer_id=c2.id,
                rating=5,
                comment='Perfeita para o verão!'
            )
        )

        reviews.append(
            Review(
                user_id=u2.id,
                beer_id=c4.id,
                rating=4,
                comment='Leve e fácil de beber.'
            )
        )

        reviews.append(
            Review(
                user_id=u2.id,
                beer_id=c1.id,
                rating=1,
                comment='Muito amarga para mim.'
            )
        )

        reviews.append(
            Review(
                user_id=u3.id,
                beer_id=c5.id,
                rating=5,
                comment='Nota 5 para essa Stout'
            )
        )

        reviews.append(
            Review(
                user_id=u2.id,
                beer_id=c5.id,
                rating=4,
                comment='Stout ok.'
            )
        )

        reviews.append(
            Review(
                user_id=u1.id,
                beer_id=c5.id,
                rating=4,
                comment='Stout ok.'
            )
        )

        print('Dados simulados carregados.')
        sleep(1)

    except KeyboardInterrupt:
        print('\n[INFO] Execução interrompida externamente.')
        sys.exit(0)


# FUNÇÕES DE INTEGRAÇÃO COM IA

def show_simple_beer_list(beer_list: List[Beer]) -> str:
    """ Uma listagem simplificada para o menu de avaliação. """

    print('\n--- Cervejas Disponíveis ---')

    if not beer_list:
        return 'Nenhuma cerveja cadastrada.'

    output = ''

    for beer in beer_list:
        output += (
            f'ID: {beer.id} | '
            f'Nome: {beer.name} | '
            f'Estilo: {beer.style}\n'
        )

    return output


def login_user() -> User | None:
    """ Função simplificada para login por ID. """

    print('\n--- Login de Usuário ---')

    if not users:
        print('Nenhum usuário cadastrado.')
        return None

    for user in users:
        print(f'ID: {user.id} - Nome: {user.name}')

    try:
        user_id = int(input('Digite o ID do usuário para logar: '))

        found_user = next(
            (u for u in users if u.id == user_id),
            None
        )

        if found_user:
            print(f'Logado como: {found_user.name}')
            return found_user

        print('ID inválido.')
        return None

    except ValueError:
        print('Entrada inválida.')
        return None


def show_ai_recommendation() -> None:
    """ Exibe recomendações personalizadas. """

    logged_user = login_user()

    if logged_user is None:
        return

    ai_system = RecommenderSystem(
        all_beers=beers,
        all_reviews=reviews
    )

    print(
        f'\n--- IA: Recomendação Personalizada '
        f'para {logged_user.name} ---'
    )

    recommended_ids = ai_system.recommend_by_content(
        user_id=logged_user.id,
        top_n=3
    )

    if not recommended_ids:
        print(
            'A IA não encontrou recomendações '
            'personalizadas. Chamando fallback.'
        )

        recommended_ids = ai_system.recommend_popular_beers(
            top_n=3
        )

    print('\n✅ Cervejas Recomendadas:')

    for index, beer_id in enumerate(recommended_ids):

        recommended_beer = next(
            (beer for beer in beers if beer.id == beer_id),
            None
        )

        if recommended_beer:
            print(
                f'{index + 1}. '
                f'{recommended_beer.name} '
                f'(Estilo: {recommended_beer.style})'
            )

        else:
            print(
                f'{index + 1}. '
                f'Cerveja ID {beer_id} não encontrada.'
            )

    sleep(5)


def user_ai_menu() -> None:
    """ Menu do módulo de usuários e IA. """

    while True:

        print(f'{LOGO:=^31}')
        print('== MÓDULO DE USUÁRIOS/IA ==')
        print('1 - Ver Usuários')
        print('2 - Avaliar Cerveja')
        print('3 - Gerar Recomendação')
        print('4 - Voltar')

        try:
            option = int(input('Digite uma opção: '))

            if option == 1:

                for user in users:
                    print(user)
                    print('-' * 20)

                sleep(3)

            elif option == 2:

                logged_user = login_user()

                if logged_user:
                    logged_user.review_beer(
                        beers,
                        show_simple_beer_list
                    )

            elif option == 3:
                show_ai_recommendation()

            elif option == 4:
                return

            else:
                print('Opção inválida!')
                sleep(2)

        except ValueError:
            print('Entrada inválida!')
            sleep(2)


# MENU PRINCIPAL

def main_menu() -> None:

    while True:

        try:
            print(f'{LOGO:=^31}')
            print('=' * 31)
            print('Menu')
            print('1 - Cadastrar Cerveja')
            print('2 - Deletar Cerveja')
            print('3 - Editar Cerveja')
            print('4 - Consultar Cerveja')
            print('5 - Mostrar Listagem')
            print('6 - Módulo Usuário/IA')
            print('7 - Sair')
            print('Digite uma opção: ', end='')

            option = int(input())

            if option == 1:
                register_beer()

            elif option == 2:
                delete_beer()

            elif option == 3:
                edit_beer()

            elif option == 4:
                search_beer()

            elif option == 5:
                show_beer_list(beers)

            elif option == 6:
                user_ai_menu()

            elif option == 7:
                print('Obrigado por usar o AppBeer!')
                sleep(2)
                break

            else:
                print('Opção inválida!')
                sleep(2)

        except ValueError:
            print('Digite apenas números.')
            sleep(2)

        except KeyboardInterrupt:
            print('\n[INFO] Execução interrompida.')
            sleep(1)
            break


def register_beer() -> None:

    print(f'{LOGO:=^31}')
    print('Cadastro de Cerveja')
    print('=' * 31)

    while True:

        name = input(
            'Informe o nome da cerveja: '
        ).strip()

        if name == '':
            print('Nome obrigatório!')
            sleep(2)

        else:
            break

    while True:

        try:
            alcohol_content = float(
                input(
                    'Informe o teor alcoólico: '
                ).strip()
            )
            break

        except ValueError:
            print('Digite apenas números!')

    while True:

        try:
            volume = int(
                input(
                    'Informe o volume (ml): '
                ).strip()
            )
            break

        except ValueError:
            print('Digite apenas números!')

    while True:

        beer_type = input(
            'Informe o tipo '
            '(Artesanal ou Comum): '
        ).strip().lower()

        if beer_type == '':
            print('Tipo obrigatório!')
            sleep(2)
            continue

        if beer_type not in ('artesanal', 'comum'):
            print('Tipo inválido!')
            sleep(2)
            continue

        break

    while True:

        style = input(
            'Informe o estilo: '
        ).strip()

        if style == '':
            print('Estilo obrigatório!')
            sleep(2)

        else:
            break

    beer = Beer(
        name=name,
        alcohol_content=alcohol_content,
        volume=volume,
        beer_type=beer_type,
        style=style
    )

    beers.append(beer)

    print(
        f"Cerveja '{beer.name}' "
        f'cadastrada com sucesso!'
    )

    sleep(3)


def delete_beer() -> None:

    print(f'{LOGO:=^31}')
    print('Deletar Cerveja')
    print('=' * 31)

    if not beers:
        print('Não há cervejas cadastradas.')
        sleep(2)
        return

    try:
        beer_id = int(
            input(
                'Informe o ID da cerveja: '
            ).strip()
        )

    except ValueError:
        print('ID inválido!')
        sleep(2)
        return

    beer_to_remove = next(
        (beer for beer in beers if beer.id == beer_id),
        None
    )

    if beer_to_remove:
        beers.remove(beer_to_remove)
        print('Cerveja removida com sucesso!')

    else:
        print('Cerveja não encontrada.')

    sleep(3)


def edit_beer() -> None:

    print(f'{LOGO:=^31}')
    print('Editar Cerveja')
    print('=' * 31)

    if not beers:
        print('Não existem cervejas cadastradas!')
        sleep(2)
        return

    try:
        beer_id = int(
            input(
                'Informe o ID da cerveja: '
            ).strip()
        )

    except ValueError:
        print('ID inválido!')
        sleep(2)
        return

    beer_to_edit = next(
        (beer for beer in beers if beer.id == beer_id),
        None
    )

    if beer_to_edit:
        edit_menu(beer_to_edit)

    else:
        print('Cerveja não encontrada.')
        sleep(2)


def edit_menu(beer: Beer) -> None:

    while True:

        print('O que deseja editar?')
        print('1 - Nome')
        print('2 - Teor alcoólico')
        print('3 - Volume')
        print('4 - Tipo')
        print('5 - Estilo')
        print('6 - Voltar')

        try:
            option = int(
                input('Digite a opção: ').strip()
            )

        except ValueError:
            print('Opção inválida!')
            continue

        if option == 1:

            new_name = input(
                'Digite o novo nome: '
            ).strip()

            beer.name = new_name

        elif option == 2:

            try:
                new_alcohol_content = float(
                    input(
                        'Digite o novo teor alcoólico: '
                    ).strip()
                )

                beer.alcohol_content = new_alcohol_content

            except ValueError:
                print('Valor inválido!')
                continue

        elif option == 3:

            try:
                new_volume = int(
                    input(
                        'Digite o novo volume: '
                    ).strip()
                )

                beer.volume = new_volume

            except ValueError:
                print('Valor inválido!')
                continue

        elif option == 4:

            new_type = input(
                'Digite o novo tipo: '
            ).strip()

            beer.beer_type = new_type

        elif option == 5:

            new_style = input(
                'Digite o novo estilo: '
            ).strip()

            beer.style = new_style

        elif option == 6:
            return

        else:
            print('Opção inválida!')
            continue

        print('Cerveja atualizada com sucesso!')
        sleep(1)


def search_beer() -> None:

    print(f'{LOGO:=^31}')
    print('Consulta de Cerveja')
    print('=' * 31)

    if not beers:
        print('Não existem cervejas cadastradas.')
        sleep(2)
        return

    try:
        search_id = int(
            input(
                'Informe o ID da cerveja: '
            ).strip()
        )

    except ValueError:
        print('ID inválido!')
        sleep(2)
        return

    found_beer = next(
        (beer for beer in beers if beer.id == search_id),
        None
    )

    if found_beer:
        print(found_beer)

    else:
        print('Cerveja não encontrada.')

    sleep(3)


def show_beer_list(beer_list: List[Beer]) -> None:

    print('=========== AppBeer ===========')
    print('Listagem de Cervejas')
    print('=' * 31)

    if not beer_list:
        print('Nenhuma cerveja cadastrada.')
        return

    for beer in beer_list:
        print(beer)
        print('-' * 20)


if __name__ == '__main__':

    simulate_initial_data()
    main_menu()
