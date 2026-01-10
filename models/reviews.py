class Review:
    
    def __init__(self, id_usuario: int, id_cerveja: int, nota: int, comentario: str) -> None:
        # Armazena apenas os IDs (chaves) para eficiência no processamento da IA

        if not 0 <= nota <= 5:
            raise ValueError("A nota deve estar entre 0 e 5")
        
        self.__id_usuario = id_usuario
        self.__id_cerveja = id_cerveja 
        self.__nota = nota
        self.__comentario = comentario

    @property
    def id_usuario(self) -> int:
        return self.__id_usuario

    @property
    def id_cerveja(self) -> int:
        return self.__id_cerveja
    
    @property
    def nota(self) -> int:
        return self.__nota

    @property
    def comentario(self) -> str:
        return self.__comentario


    def __str__(self) -> str:
        # Inicia a string com o nome da classe
        output = f'--- {self.__class__.__name__} ---\n'
        
        # Pega o nome da classe para ajudar a limpar as chaves privadas (Name Mangling)
        class_name_prefix = f'_{self.__class__.__name__}'
        
        # Itera sobre o dicionário de atributos do objeto
        for chave, valor in self.__dict__.items():
            # Limpa o nome da chave para exibição
            # (Remove o prefixo da classe e sublinhados, ex: _Review__nota -> nota)
            chave_limpa = chave.replace(class_name_prefix, '').lstrip('_').replace('_', ' ')
            
            # Adiciona a linha formatada (Chave: Valor)
            output += f'{chave_limpa.title()}: {valor}\n'
            
        return output
