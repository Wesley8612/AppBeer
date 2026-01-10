class RecommenderSystem:
   
    def __init__(self, todas_cervejas, todas_avaliacoes):
        self.avaliacoes = todas_avaliacoes
        self.cervejas = todas_cervejas
        
        # Cria um mapa para facilitar a busca de cervejas (ID -> Objeto Cerveja)
        self.mapa_cervejas = {c.id: c for c in todas_cervejas}

    # ALGORITMO DE POPULARIDADE (MÉDIA) 
    def recommend_popular_beers(self, top_n=5):
        """
        Algoritmo Heurístico de Popularidade:
        Calcula a média das notas de todas as cervejas.
        """
        beer_ratings = {} 

        # Agrupando notas por cerveja
        for review in self.avaliacoes: 
            
            beer_id = review.id_cerveja 
            rating = review.nota
            
            if beer_id not in beer_ratings:
                beer_ratings[beer_id] = []
            
            beer_ratings[beer_id].append(rating)

        beer_averages = {}
        for beer_id, ratings in beer_ratings.items():
            if ratings:
                average = sum(ratings) / len(ratings)
                # Opcional: Critério de Votos Mínimos(Ex: só conta se tiver >= 3 votos)
                if len(ratings) >= 3: 
                    beer_averages[beer_id] = average
        
        sorted_beers = sorted(beer_averages.items(), key=lambda item: item[1], reverse=True)
        
        return [beer_id for beer_id, average in sorted_beers[:top_n]]

    # IA AVANÇADA (FILTRAGEM BASEADA EM CONTEÚDO)
    def recommend_by_content(self, id_usuario, top_n=5):
        """
        IA Nível 2: Recomendação personalizada baseada no ESTILO preferido do usuário.
        """
        # Obtendo o histórico do usuário
        avaliacoes_usuario = [
            a for a in self.avaliacoes if a.id_usuario == id_usuario
        ]
        
        # FALLBACK: Se o usuário não tem avaliações (cold start), retorne as populares
        if not avaliacoes_usuario:
            return self.recommend_popular_beers(top_n)

        # 2. Mapear Notas por Estilo
        estilos_preferencia = {}  # { 'IPA': [nota1, nota2], 'Lager': [nota3] }
        
        for avaliacao in avaliacoes_usuario:
            # Acessa o objeto Cerveja no mapa para obter o estilo
            cerveja = self.mapa_cervejas.get(avaliacao.id_cerveja)
            
            if cerveja and cerveja.estilo:
                estilo = cerveja.estilo
                nota = avaliacao.nota
                
                if estilo not in estilos_preferencia:
                    estilos_preferencia[estilo] = []
                
                estilos_preferencia[estilo].append(nota)

        # Calculando e Selecionando o melhor estilo
        melhor_estilo = None
        melhor_media = -1
        
        for estilo, notas in estilos_preferencia.items():
            media = sum(notas) / len(notas)
            if media > melhor_media:
                melhor_media = media
                melhor_estilo = estilo
        
        # Se não houver estilos avaliados, também usa fallback
        if melhor_estilo is None:
             return self.recommend_popular_beers(top_n)

        # Filtrar e Recomendar cervejas do melhor estilo (que ele ainda não viu)
        
        ids_avaliados = {a.id_cerveja for a in avaliacoes_usuario}
        
        recomendacoes_finais = []
        for id_cerveja, cerveja in self.mapa_cervejas.items():
            # A cerveja deve: 1) não ter sido avaliada E 2) ser do estilo favorito
            if id_cerveja not in ids_avaliados and cerveja.estilo == melhor_estilo:
                recomendacoes_finais.append(id_cerveja)
                
        # Se encontrou mais que o Top N, retorna apenas o Top N
        return recomendacoes_finais[:top_n]
