class Beer:
    # Contador de classe para a ordem de cadastro
    contador: int = 1

    def __init__(self, nome: str, teor: float, volume: int, tipo: str, estilo: str) -> None:
        
        self.id = Beer.contador
        self.__ordem_cadastro = Beer.contador # Código sequencial interno
        Beer.contador += 1
        
        self.__nome = nome
        self.__teor = teor
        self.__volume = volume
        self.__tipo = tipo.strip().title()
        self.__estilo = estilo.strip().title()

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str) ->None:
        self.__nome = novo_nome

    @property
    def ordem_cadastro(self) -> int:
        return self.__ordem_cadastro

    @property
    def teor(self) -> float:
        return self.__teor

    @teor.setter
    def teor(self, novo_teor: float) -> None:
        if novo_teor <= 0:
            raise ValueError('Teor alcoólico deve ser positivo.')
        self.__teor = novo_teor

    @property
    def volume(self) -> int:
        return self.__volume

    @volume.setter
    def volume(self, novo_volume: int) -> None:
        if novo_volume <= 0:
            raise ValueError('Volume deve ser positivo.')
        self.__volume = novo_volume

    @property
    def tipo(self) -> str:
        return self.__tipo

    @tipo.setter
    def tipo(self, novo_tipo: str) -> None:
        self.__tipo = novo_tipo.strip().title()

    @property
    def estilo(self) -> str:
        return self.__estilo

    @estilo.setter
    def estilo(self, novo_estilo: str) -> None:
        self.__estilo = novo_estilo.strip().title()

    def __str__(self) -> str:
        # Inicia a string com o nome da classe
        output = f'--- {self.__class__.__name__} ---\n'
        
        # Pega o nome da classe para ajudar a limpar as chaves privadas (Name Mangling)
        class_name_prefix = f'_{self.__class__.__name__}'
        
        # Itera sobre o dicionário de atributos do objeto
        for chave, valor in self.__dict__.items():
            # Limpa o nome da chave para exibição
            chave_limpa = chave.replace(class_name_prefix, '').lstrip('_').replace('_', ' ')
            
            # Adiciona a linha formatada (Chave: Valor)
            output += f'{chave_limpa.title()}: {valor}\n'
            
        return output
