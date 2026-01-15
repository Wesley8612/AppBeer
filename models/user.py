from time import sleep
from datetime import date
import re

from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.utils.validators import email_valido, senha_valida


class User:
    # 1. Adicionar o ID e o contador
    contador: int = 1

    def __init__(self, nome: str, email: str, senha: str, data_nascimento: date, genero: str ) -> None:
        self.__id = User.contador # ID único do usuário para usar na IA
        User.contador += 1
        self.avaliacoes: list[Review] = []
        
        self.__nome = nome
        self.__email = email
        self.__senha = senha
        self.__data_nascimento = data_nascimento 
        self.__genero = genero
        

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, novo_id: int) -> None:
        self.__id = novo_id
        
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
    def data_nascimento(self, nova_data_nascimento: str) -> None:
        self.__data_nascimento = nova_data_nascimento 

    @property
    def genero(self) -> str:
        return self.__genero

    @genero.setter
    def genero(self, novo_genero: str) -> None:
        self.__genero = novo_genero


    def avaliar_cerveja(self, cervejas_cadastradas: list[Beer], mostrar_listagem_func) -> None:
        print('============= AppBeer ===============')
        print('======== Avaliação de Cervejas ======')

        mostrar_listagem_func(cervejas_cadastradas)

    # Loop só para escolher a cerveja
        while True:
            try:
                avalia = int(input('Digite o ID da Cerveja que deseja avaliar: '))
            except ValueError:
                print('ID inválido! Digite apenas números.')
                continue

            cerveja_escolhida = next(
                (c for c in cervejas_cadastradas if c.id == avalia),
            None
        )

            if cerveja_escolhida is None:
                print('Cerveja não encontrada! Tente novamente.')
            else:
                break

    # Loop para nota
        while True:
            try:
                nota = int(input(f'Digite uma nota de 0 a 5 para {cerveja_escolhida.nome}: '))
                if not 0 <= nota <= 5:
                    print('A nota deve estar entre 0 e 5.')
                    continue
                break
            except ValueError:
                print('Digite apenas números para a nota.')

        comentario = input('Escreva seu comentário: ').strip()

        review = Review(
            id_usuario=self.id,
            id_cerveja=cerveja_escolhida.id,
            nota=nota,
            comentario=comentario
    )

        self.avaliacoes.append(review)
        print('Avaliação registrada com sucesso!')
        sleep(2)


    def listar_avaliacoes(self, todas_cervejas: list[Beer]) -> None:
        print('============= AppBeer ===============')
        print('======== Avaliações do usuário ======')

        if not self.avaliacoes:
            print('Não há avaliações feitas pelo usuário.')
            return

        mapa_cervejas = {c.id: c for c in todas_cervejas}

        for review in self.avaliacoes:
            cerveja_info = mapa_cervejas.get(review.id_cerveja)

            print('-' * 40)
            print(f'Usuário: {self.nome}')

            if cerveja_info:
                print(f'Cerveja: {cerveja_info.nome} ({cerveja_info.estilo})')
            else:
                print(f'Cerveja removida (ID: {review.id_cerveja})')

            print(f'Nota: {review.nota}/5')
            print(f'Comentário: {review.comentario}')
            print('-' * 40)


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
                print('Senha não válida! [Critérios: 8+ caracteres, Maiúscula, Número, Especial]')
                sleep(3)
                return
        else:
            print('Senha incorreta!Tente novamente.')
            sleep(2)
            return

    def __str__(self) -> str:
        output = f'--- {self.__class__.__name__} ---\n'
        class_name_prefix = f'_{self.__class__.__name__}'
        
        for chave, valor in self.__dict__.items():
            if chave == 'avaliacoes':
                output += f'Total de Avaliações: {len(valor)}\n'
                continue

            chave_limpa = chave.replace(class_name_prefix, '').lstrip('_').replace('_', ' ')
            
            # Formatação especial para a data
            if chave_limpa == 'data nascimento' and isinstance(valor, date):
                valor = valor.strftime('%d/%m/%Y')
                
            output += f'{chave_limpa.title()}: {valor}\n'
            
        return output
