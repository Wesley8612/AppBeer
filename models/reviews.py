class Review:

    def __init__(self, user_id: int, beer_id: int, rating: int, comment: str) -> None:
        # Armazena apenas os IDs (chaves) para eficiência no processamento da IA

        if not 0 <= rating <= 5:
            raise ValueError("The rating must be between 0 and 5.")

        self.__user_id = user_id
        self.__beer_id = beer_id
        self.__rating = rating
        self.__comment = comment

    @property
    def user_id(self) -> int:
        return self.__user_id

    @property
    def beer_id(self) -> int:
        return self.__beer_id

    @property
    def rating(self) -> int:
        return self.__rating

    @property
    def comment(self) -> str:
        return self.__comment

    def __str__(self) -> str:
        # Inicia a string com o nome da classe
        output = f'--- {self.__class__.__name__} ---\n'

        # Pega o nome da classe para ajudar a limpar as chaves privadas (Name Mangling)
        class_name_prefix = f'_{self.__class__.__name__}'

        # Itera sobre o dicionário de atributos do objeto
        for key, value in self.__dict__.items():

            # Limpa o nome da chave para exibição
            key_clean = key.replace(class_name_prefix, '').lstrip('_').replace('_', ' ')

            # Adiciona a linha formatada
            output += f'{key_clean.title()}: {value}\n'

        return output
