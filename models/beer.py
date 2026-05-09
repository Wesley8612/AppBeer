class Beer:
    # Contador de classe para a ordem de cadastro
    counter: int = 1

    def __init__(
        self,
        name: str,
        alcohol_content: float,
        volume: int,
        beer_type: str,
        style: str
    ) -> None:

        self.id = Beer.counter
        self.__registration_order = Beer.counter  # Código sequencial interno
        Beer.counter += 1

        self.__name = name
        self.__alcohol_content = alcohol_content
        self.__volume = volume
        self.__beer_type = beer_type.strip().title()
        self.__style = style.strip().title()

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, new_name: str) -> None:
        self.__name = new_name

    @property
    def registration_order(self) -> int:
        return self.__registration_order

    @property
    def alcohol_content(self) -> float:
        return self.__alcohol_content

    @alcohol_content.setter
    def alcohol_content(self, new_alcohol_content: float) -> None:
        if new_alcohol_content <= 0:
            raise ValueError('Teor alcoólico deve ser positivo.')

        self.__alcohol_content = new_alcohol_content

    @property
    def volume(self) -> int:
        return self.__volume

    @volume.setter
    def volume(self, new_volume: int) -> None:
        if new_volume <= 0:
            raise ValueError('Volume deve ser positivo.')

        self.__volume = new_volume

    @property
    def beer_type(self) -> str:
        return self.__beer_type

    @beer_type.setter
    def beer_type(self, new_beer_type: str) -> None:
        self.__beer_type = new_beer_type.strip().title()

    @property
    def style(self) -> str:
        return self.__style

    @style.setter
    def style(self, new_style: str) -> None:
        self.__style = new_style.strip().title()

    def __str__(self) -> str:
        # Inicia a string com o nome da classe
        output = f'--- {self.__class__.__name__} ---\n'

        # Pega o nome da classe para ajudar a limpar as chaves privadas (Name Mangling)
        class_name_prefix = f'_{self.__class__.__name__}'

        # Itera sobre o dicionário de atributos do objeto
        for key, value in self.__dict__.items():

            # Limpa o nome da chave para exibição
            key_clean = key.replace(class_name_prefix, '').lstrip('_').replace('_', ' ')

            # Adiciona a linha formatada (Chave: Valor)
            output += f'{key_clean.title()}: {value}\n'

        return output
