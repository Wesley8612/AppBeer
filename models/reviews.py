from models.user import User
from models.beer import Beer

class Review:

    def __init__(self, user: User, beer: Beer, nota: int, comentario: str) -> None:
        self.__user = user
        self.__beer = beer
        self.__nota = nota
        self.__comentario = comentario

    @property
    def user (self) -> User:
        return self.__user

    @property
    def beer(self) -> Beer:
        return self.__beer

    @property
    def nota(self) -> int:
        return self.__nota

    @property
    def comentario(self) -> str:
        return self.__comentario

    def __str__(self) -> str:
        return (f'User: {self.user.nome} \nCerveja: {self.beer.nome} \nCodigo: {self.beer.codigo} '
                f'\nNota: {self.nota}/5 \nComentário: {self.comentario}')
