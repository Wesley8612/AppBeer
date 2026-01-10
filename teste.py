from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.models.user import User


cerveja: Beer = Beer('Baden', 5, 473, 'Artesanal', 'Lager')
print(cerveja)
print('\n')

usuario = User('João', 'João123@hotmail.com', 'João123')

#email_digitado = input('Email: ')
#senha_digitada = input('Senha: ')

#if usuario.autenticar(email_digitado, senha_digitada):
   # print('Deu certo!')
#else:
    #print('Email ou senha incorretos!')

#usuario.mudar_email()
#usuario.mudar_senha()

# Teste classe Review

usuario1 = User('Beethoven', 'beethoven123@gmail.com',  '12345')
cerveja1 = Beer('Laut', 5.5, 600, 'artesanal', 'lager')

review = Review(usuario1, cerveja1, 5 , 'Leve e agradável')
print(review)