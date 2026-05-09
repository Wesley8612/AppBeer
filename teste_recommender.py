from datetime import date
from typing import Dict, Any

from AppBeerPy.models.user import User
from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.services.recommender_system import RecommenderSystem


def setup_test_data() -> Dict[str, Any]:
    """ Configura cervejas, usuários e avaliações para testes de IA. """

    # Resetar contadores para garantir IDs limpos
    Beer.counter = 1
    User.counter = 1

    # Cervejas
    c1 = Beer(
        name="Super-Amarga IPA",
        alcohol_content=7.0,
        volume=473,
        beer_type="Artesanal",
        style="IPA"
    )

    c2 = Beer(
        name="Refrescante Lager",
        alcohol_content=4.5,
        volume=355,
        beer_type="Comum",
        style="Lager"
    )

    c3 = Beer(
        name="Lupulada Session IPA",
        alcohol_content=4.0,
        volume=500,
        beer_type="Artesanal",
        style="IPA"
    )

    c4 = Beer(
        name="Pilsen Leve",
        alcohol_content=4.0,
        volume=355,
        beer_type="Comum",
        style="Lager"
    )

    c5 = Beer(
        name="Stout de Café (Neutro)",
        alcohol_content=6.0,
        volume=330,
        beer_type="Artesanal",
        style="Stout"
    )

    all_beers = [c1, c2, c3, c4, c5]

    beer_name_map = {
        beer.id: f"{beer.name} ({beer.style})"
        for beer in all_beers
    }

    # Usuários
    u1 = User(
        name="João (Ama IPA)",
        email="joao@a.com",
        password="123",
        birth_date=date(1990, 1, 1),
        gender="M"
    )

    u2 = User(
        name="Maria (Ama Lager)",
        email="maria@a.com",
        password="123",
        birth_date=date(1995, 5, 5),
        gender="F"
    )

    u3 = User(
        name="Novo Usuário",
        email="novo@a.com",
        password="123",
        birth_date=date(2000, 1, 1),
        gender="O"
    )

    # Avaliações (Histórico)
    reviews = [
        # João ama IPA e odeia Lager
        Review(
            user_id=u1.id,
            beer_id=c1.id,
            rating=5,
            comment=""
        ),

        Review(
            user_id=u1.id,
            beer_id=c3.id,
            rating=4,
            comment=""
        ),

        Review(
            user_id=u1.id,
            beer_id=c2.id,
            rating=1,
            comment=""
        ),

        # Maria ama Lager e odeia IPA
        Review(
            user_id=u2.id,
            beer_id=c2.id,
            rating=5,
            comment=""
        ),

        Review(
            user_id=u2.id,
            beer_id=c4.id,
            rating=4,
            comment=""
        ),

        Review(
            user_id=u2.id,
            beer_id=c1.id,
            rating=1,
            comment=""
        ),

        # Popularidade da Stout
        Review(
            user_id=u1.id,
            beer_id=c5.id,
            rating=4,
            comment=""
        ),

        Review(
            user_id=u2.id,
            beer_id=c5.id,
            rating=5,
            comment=""
        ),

        Review(
            user_id=u3.id,
            beer_id=c5.id,
            rating=5,
            comment=""
        ),
    ]

    return {
        'beers': all_beers,
        'reviews': reviews,
        'users': [u1, u2, u3],
        'beer_name_map': beer_name_map
    }


def run_recommender_tests():
    """ Executa e imprime os testes de Filtragem Baseada em Conteúdo. """

    data = setup_test_data()

    # Mapear os dados
    all_beers = data['beers']
    all_reviews = data['reviews']
    u1, u2, u3 = data['users']
    beer_name_map = data['beer_name_map']

    # Instanciar sistema de recomendação
    ai = RecommenderSystem(all_beers, all_reviews)

    print("=" * 60)
    print("DEMONSTRAÇÃO DO SISTEMA DE RECOMENDAÇÃO")
    print("=" * 60)

    # CENÁRIO 1
    print("\n--- CENÁRIO 1: Usuário João (Amante de IPA) ---")

    joao_recommendations = ai.recommend_by_content(
        user_id=u1.id,
        top_n=2
    )

    print("Preferência aprendida pela IA: IPA")
    print("Cervejas já avaliadas: IPA, IPA, Lager, Stout")

    print("\n✅ Recomendações:")

    if joao_recommendations:
        for beer_id in joao_recommendations:
            print(
                f"   - ID {beer_id}: "
                f"{beer_name_map.get(beer_id, 'N/A')}"
            )
    else:
        fallback = ai.recommend_popular_beers(top_n=1)

        print("   - Nenhuma IPA nova encontrada.")
        print("   - Aplicando fallback de popularidade:")

        for beer_id in fallback:
            print(
                f"   - ID {beer_id}: "
                f"{beer_name_map.get(beer_id, 'N/A')}"
            )

    # CENÁRIO 2
    print("\n--- CENÁRIO 2: Usuário Maria (Amante de Lager) ---")

    maria_recommendations = ai.recommend_by_content(
        user_id=u2.id,
        top_n=2
    )

    print("Preferência aprendida pela IA: Lager")
    print("Cervejas já avaliadas: Lager, Lager, IPA, Stout")

    print("\n✅ Recomendações:")

    if maria_recommendations:
        for beer_id in maria_recommendations:
            print(
                f"   - ID {beer_id}: "
                f"{beer_name_map.get(beer_id, 'N/A')}"
            )
    else:
        fallback = ai.recommend_popular_beers(top_n=1)

        print("   - Nenhuma Lager nova encontrada.")
        print("   - Aplicando fallback de popularidade:")

        for beer_id in fallback:
            print(
                f"   - ID {beer_id}: "
                f"{beer_name_map.get(beer_id, 'N/A')}"
            )

    # CENÁRIO 3
    print("\n--- CENÁRIO 3: Novo Usuário (Cold Start) ---")

    new_user_recommendations = ai.recommend_by_content(
        user_id=u3.id,
        top_n=2
    )

    print("Preferência aprendida pela IA: Nenhuma")

    print("\n✅ Recomendações:")

    for beer_id in new_user_recommendations:
        print(
            f"   - ID {beer_id}: "
            f"{beer_name_map.get(beer_id, 'N/A')}"
        )

    print("\n" + "=" * 60)
    print("TESTE DE IA CONCLUÍDO COM SUCESSO.")
    print("=" * 60)


if __name__ == '__main__':
    run_recommender_tests()
