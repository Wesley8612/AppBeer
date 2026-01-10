class Beer:
    # Contador de classe para a ordem de cadastro
    contador: int = 1

    def __init__(self, id_cerveja: int, nome: str, teor: float, volume: int, tipo: str, estilo: str) -> None:
        self.id = id_cerveja # Será usado para a IA
        
        self.__nome = nome
        self.__ordem_cadastro = Beer.contador # Código sequencial interno
        Beer.contador += 1
        
        self.__teor = teor
        self.__volume = volume
        self.__tipo = tipo
        self.__estilo = estilo 

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str) ->None:
        self.__nome = novo_nome

    @property
    def ordem_cadastro(self) -> int:
        return self.__ordem_cadastro

    @ordem_cadastro.setter
    def ordem_cadastro(self, nova_ordem_cadastro: int) -> None:
        self.__ordem_cadastro = nova_ordem_cadastro

    @property
    def teor(self) -> float:
        return self.__teor

    @teor.setter
    def teor(self, novo_teor: float) -> None:
        self.__teor = novo_teor

    @property
    def volume(self) -> int:
        return self.__volume

    @volume.setter
    def volume(self, novo_volume: int) -> None:
        self.__volume = novo_volume

    @property
    def tipo(self) -> str:
        return self.__tipo

    @tipo.setter
    def tipo(self, novo_tipo: str) -> None:
        self.__tipo = novo_tipo

    @property
    def estilo(self) -> str:
        return self.__estilo

    @estilo.setter
    def estilo(self, novo_estilo: str) -> None:
        self.__estilo = novo_estilo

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
