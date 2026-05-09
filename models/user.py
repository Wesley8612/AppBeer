from time import sleep
from datetime import date

from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.utils.validators import valid_email, valid_password


class User:
    # 1. Adicionar o ID e o contador
    counter: int = 1

    def __init__(
        self,
        name: str,
        email: str,
        password: str,
        birth_date: date,
        gender: str
    ) -> None:

        self.__id = User.counter  # ID único do usuário para usar na IA
        User.counter += 1

        self.reviews: list[Review] = []

        self.__name = name
        self.__email = email
        self.__password = password
        self.__birth_date = birth_date
        self.__gender = gender

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, new_id: int) -> None:
        self.__id = new_id

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, new_name: str) -> None:
        self.__name = new_name

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, new_email: str) -> None:
        self.__email = new_email

    @property
    def password(self) -> str:
        return self.__password

    @password.setter
    def password(self, new_password: str) -> None:
        self.__password = new_password

    @property
    def birth_date(self) -> date:
        return self.__birth_date

    @birth_date.setter
    def birth_date(self, new_birth_date: date) -> None:
        self.__birth_date = new_birth_date

    @property
    def gender(self) -> str:
        return self.__gender

    @gender.setter
    def gender(self, new_gender: str) -> None:
        self.__gender = new_gender

    def review_beer(
        self,
        registered_beers: list[Beer],
        show_beer_list_func
    ) -> None:

        print('============= AppBeer ===============')
        print('======== Avaliação de Cervejas ======')

        show_beer_list_func(registered_beers)

        # Loop só para escolher a cerveja
        while True:
            try:
                beer_id = int(input('Digite o ID da Cerveja que deseja avaliar: '))
            except ValueError:
                print('ID inválido! Digite apenas números.')
                continue

            selected_beer = next(
                (beer for beer in registered_beers if beer.id == beer_id),
                None
            )

            if selected_beer is None:
                print('Cerveja não encontrada! Tente novamente.')
            else:
                break

        # Loop para nota
        while True:
            try:
                rating = int(
                    input(f'Digite uma nota de 0 a 5 para {selected_beer.name}: ')
                )

                if not 0 <= rating <= 5:
                    print('A nota deve estar entre 0 e 5.')
                    continue

                break

            except ValueError:
                print('Digite apenas números para a nota.')

        comment = input('Escreva seu comentário: ').strip()

        review = Review(
            user_id=self.id,
            beer_id=selected_beer.id,
            rating=rating,
            comment=comment
        )

        self.reviews.append(review)

        print('Avaliação registrada com sucesso!')
        sleep(2)

    def list_reviews(self, all_beers: list[Beer]) -> None:
        print('============= AppBeer ===============')
        print('======== Avaliações do usuário ======')

        if not self.reviews:
            print('Não há avaliações feitas pelo usuário.')
            return

        beer_map = {beer.id: beer for beer in all_beers}

        for review in self.reviews:
            beer_info = beer_map.get(review.beer_id)

            print('-' * 40)
            print(f'Usuário: {self.name}')

            if beer_info:
                print(f'Cerveja: {beer_info.name} ({beer_info.style})')
            else:
                print(f'Cerveja removida (ID: {review.beer_id})')

            print(f'Nota: {review.rating}/5')
            print(f'Comentário: {review.comment}')
            print('-' * 40)

    def authenticate(self, email: str, password: str) -> bool:
        return self.email == email and self.password == password

    def change_email(self) -> None:
        print('============= AppBeer ===============')
        print('======== Mudar e-mail ======')

        user_email: str = input('Digite aqui o e-mail atual: ')

        if user_email == self.__email:

            new_email: str = input('Digite o novo e-mail: ').strip()

            if valid_email(new_email):
                self.__email = new_email
                print('E-mail alterado com sucesso!')
                sleep(2)

            else:
                print('E-mail inválido! Tente novamente.')
                sleep(2)
                return

        else:
            print('E-mail não encontrado! Tente novamente.')
            sleep(2)
            return

    def change_password(self) -> None:
        print('============= AppBeer ===============')
        print('======== Mudar senha ======')

        user_password: str = input('Digite aqui a sua senha atual: ')

        if user_password == self.__password:

            new_password: str = input('Digite a nova senha: ').strip()

            if valid_password(new_password):
                self.__password = new_password
                print('Senha alterada com sucesso!')
                sleep(2)

            else:
                print('Senha não válida! [Critérios: 8+ caracteres, Maiúscula, Número, Especial]')
                sleep(3)
                return

        else:
            print('Senha incorreta! Tente novamente.')
            sleep(2)
            return

    def __str__(self) -> str:

        output = f'--- {self.__class__.__name__} ---\n'

        class_name_prefix = f'_{self.__class__.__name__}'

        for key, value in self.__dict__.items():

            if key == 'reviews':
                output += f'Total de Avaliações: {len(value)}\n'
                continue

            clean_key = (
                key.replace(class_name_prefix, '')
                .lstrip('_')
                .replace('_', ' ')
            )

            # Formatação especial para a data
            if clean_key == 'birth date' and isinstance(value, date):
                value = value.strftime('%d/%m/%Y')

            output += f'{clean_key.title()}: {value}\n'

        return output
