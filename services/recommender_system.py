from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review


class RecommenderSystem:

    def __init__(
        self,
        all_beers: list[Beer],
        all_reviews: list[Review]
    ):

        self.reviews = all_reviews
        self.beers = all_beers

        # Cria um mapa para facilitar a busca de cervejas (ID -> Objeto Cerveja)
        self.beer_map = {beer.id: beer for beer in all_beers}

    # ALGORITMO DE POPULARIDADE (MÉDIA)
    def recommend_popular_beers(self, top_n=5):
        """
        Algoritmo Heurístico de Popularidade:
        Calcula a média das notas de todas as cervejas.
        """

        beer_ratings = {}

        # Agrupando notas por cerveja
        for review in self.reviews:

            beer_id = review.beer_id
            rating = review.rating

            if beer_id not in beer_ratings:
                beer_ratings[beer_id] = []

            beer_ratings[beer_id].append(rating)

        beer_averages = {}

        for beer_id, ratings in beer_ratings.items():

            if ratings:

                average = sum(ratings) / len(ratings)

                # Só considera cervejas com ao menos 3 avaliações
                if len(ratings) >= 3:
                    beer_averages[beer_id] = average

        sorted_beers = sorted(
            beer_averages.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return [
            beer_id
            for beer_id, _ in sorted_beers[:top_n]
        ]

    # IA AVANÇADA (FILTRAGEM BASEADA EM CONTEÚDO)
    def recommend_content_based(self, user_id, top_n=5):
        """
        IA Nível 2:
        Recomendação personalizada baseada no ESTILO preferido do usuário.
        """

        # Obtendo o histórico do usuário
        user_reviews = [
            review
            for review in self.reviews
            if review.user_id == user_id
        ]

        # FALLBACK: Se o usuário não tem avaliações (cold start)
        if not user_reviews:
            return self.recommend_popular_beers(top_n)

        # Mapear notas por estilo
        style_preferences = {}

        for review in user_reviews:

            # Busca o objeto cerveja para obter o estilo
            beer = self.beer_map.get(review.beer_id)

            if beer and beer.style:

                style = beer.style
                rating = review.rating

                if style not in style_preferences:
                    style_preferences[style] = []

                style_preferences[style].append(rating)

        # Calculando o estilo favorito
        best_style = None
        best_average = -1

        for style, ratings in style_preferences.items():

            average = sum(ratings) / len(ratings)

            if average > best_average:
                best_average = average
                best_style = style

        # Se não houver estilos avaliados, usa fallback
        if best_style is None:
            return self.recommend_popular_beers(top_n)

        # IDs das cervejas já avaliadas
        reviewed_ids = {
            review.beer_id
            for review in user_reviews
        }

        # Recomenda apenas cervejas do estilo favorito
        # que o usuário ainda não avaliou
        final_recommendations = []

        for beer_id, beer in self.beer_map.items():

            if (
                beer_id not in reviewed_ids
                and beer.style == best_style
            ):
                final_recommendations.append(beer_id)

        # Retorna apenas o Top N
        return final_recommendations[:top_n]
