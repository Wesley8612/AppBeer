from models.beer import Beer
from main import cervejas, mostrar_listagem
from time import sleep
from utils.validators import email_valido, senha_valida
import re
from datetime import date


class User:

    def __init__(self, nome: str, email: str, senha: str, data_nascimento: date, genero: str ) -> None:
        self.__nome = nome
        self.__email = email
        self.__senha = senha
        self.__data_nascimento = data_nascimento 
        self.__genero = genero
        self.avaliacoes = [] # lista para armazenar avaliações feitas pelo usuário.

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str) -> None:
        self.__nome = novo_nome

    @property
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, novo_email: str) -> None:
        self.__email = novo_email

    @property
    def senha(self) -> str:
        return self.__senha

    @senha.setter
    def senha(self, nova_senha: str) -> None:
        self.__senha = nova_senha

    @property
    def data_nascimento(self) -> date:
        return self.__data_nascimento

    @data_nascimento.setter
    def nome(self, nova_data_nascimento: str) -> None:
        self.__data_nascimento = nova_data_nascimento

    @property
    def genero(self) -> str:
        return self.__genero

    @genero.setter
    def genero(self, novo_genero: str) -> None:
        self.__genero = novo_genero


    def avaliar_cerveja(self) -> None:
        from models.reviews import Review # Deixar aqui, por enquanto para evitar erros.
        """ Esta função deve pedir ao usuário o nome da cerveja e através dela, vai atribuir uma
        nota e também deixar um comentário.
         """
        print('============= AppBeer ===============')
        print('======== Avaliação de Cervejas ======')
        try:
            print(mostrar_listagem())
            avalia: int = int(input('Digite o código da Cerveja que deseja avaliar: '))
        except ValueError:
            print('Código inválido! Tente novamente!')
            sleep(2)
            return

        # Procurando cerveja pelo código
        cerveja_escolhida = None

        for cerveja in cervejas:
            if cerveja.codigo == avalia:
                cerveja_escolhida = cerveja
                break

        if cerveja_escolhida is None:
            print('Cerveja não encontrada!')
            return

        try:
            nota: int = int(input(f'Digite uma nota de 0 a 5 para a {cerveja_escolhida.nome}: '))
            if nota < 0 or nota > 5:
                print('Nota inválida! Ela deve estar entre 0 a 5!')
                return
        except ValueError:
            print('Valor inválido! A nota deve ser um número inteiro!')
            return

        comentario: str = input('Escreva seu comentário: ').strip()
        if not comentario:
            print('É obrigatório deixar o comentário para completar a avaliação!')
            return

        # Criei um objeto do tipo Review para colocar todas as características de uma review.
        review = Review(user=self, beer=cerveja_escolhida, nota=nota,comentario=comentario)

        self.avaliacoes.append(review)

        print('Avaliação registrada com sucesso!')
        sleep(2)


    def listar_avaliacoes(self) -> None:
        """ Esta função vai pegar todas as avaliações feitas buscando por cervejas, ou seja, todas as
        avaliações de cerveja X, Y, etc.
        """
        print('============= AppBeer ===============')
        print('======== Avaliações do usuário ======')

        if not self.avaliacoes:
            print('Não há avaliações feitas pelo usuário.')
            return

        for review in self.avaliacoes:
            print('-' * 30)
            print(review)
            print('-' * 30)


    def autenticar(self, email: str, senha: str) -> bool:
        return self.email == email and self.senha == senha


    def mudar_email(self) -> None:
        print('============= AppBeer ===============')
        print('======== Mudar e-mail ======')

        email_usuario: str = input('Digite aqui o e-mail atual: ')

        if email_usuario == self.__email:
            novo_email: str = input('Digite o novo e-email: ').strip()
            
            if email_valido(novo_email):
                self.__email = novo_email
                print('E-mail alterado com sucesso!')
                sleep(2)
            else:
                print('E-mail inválido!Tente novamente.')
                sleep(2)
                return
        else:
            print('E-mail não encontrado! Tente novamente.')
            sleep(2)
            return


    def mudar_senha(self) -> None:
        print('============= AppBeer ===============')
        print('======== Mudar senha ======')

        senha_usuario: str = input('Digite aqui a sua senha atual: ')

        if senha_usuario == self.__senha:
            nova_senha: str = input('Digite a nova senha: ').strip()
            
            if senha_valida(nova_senha):
                self.__senha = nova_senha
                print('Senha alterada com sucesso!')
                sleep(2)
            else:
                print('Senha não válida! Ela deve conter pelo menos:')
                print('- 8 caracteres')
                print('- Uma letra maiúscula')
                print('- Um número')
                print('- Um caractere especial (ex: !, @, #, etc)')
                return
        else:
            print('Senha incorreta!Tente novamente.')
            sleep(2)
            return
