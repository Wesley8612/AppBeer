from datetime import date

from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.models.user import User


beer: Beer = Beer(
    name='Baden',
    alcohol_content=5,
    volume=473,
    beer_type='Artesanal',
    style='Lager'
)

print(beer)
print('\n')


user = User(
    name='João',
    email='joao123@hotmail.com',
    password='João123',
    birth_date=date(2000, 1, 1),
    gender='M'
)

# email_input = input('Email: ')
# password_input = input('Senha: ')

# if user.authenticate(email_input, password_input):
#     print('Deu certo!')
# else:
#     print('Email ou senha incorretos!')

# user.change_email()
# user.change_password()


# Teste classe Review

user1 = User(
    name='Beethoven',
    email='beethoven123@gmail.com',
    password='12345',
    birth_date=date(2000, 1, 1),
    gender='M'
)

beer1 = Beer(
    name='Laut',
    alcohol_content=5.5,
    volume=600,
    beer_type='artesanal',
    style='lager'
)

review = Review(
    user_id=user1.id,
    beer_id=beer1.id,
    rating=5,
    comment='Leve e agradável'
)

print(review)
