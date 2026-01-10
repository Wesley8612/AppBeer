from datetime import date
from typing import List, Dict, Any

from AppBeerPy.models.user import User
from AppBeerPy.models.beer import Beer
from AppBeerPy.models.reviews import Review
from AppBeerPy.services.recommender_system import RecommenderSystem


def setup_test_data() -> Dict[str, Any]:
    """ Configura cervejas, usuários e avaliações para testes de IA. """
    
    # Resetar contadores para garantir IDs limpos
    Beer.contador = 1
    User.contador = 1

    # Cervejas (IDs 101 a 105)
    c1 = Beer(id_cerveja=101, nome="Super-Amarga IPA", teor=7.0, volume=473, tipo="Artesanal", estilo="IPA")
    c2 = Beer(id_cerveja=102, nome="Refrescante Lager", teor=4.5, volume=355, tipo="Comum", estilo="Lager")
    c3 = Beer(id_cerveja=103, nome="Lupulada Session IPA", teor=4.0, volume=500, tipo="Artesanal", estilo="IPA")
    c4 = Beer(id_cerveja=104, nome="Pilsen Leve", teor=4.0, volume=355, tipo="Comum", estilo="Lager")
    c5 = Beer(id_cerveja=105, nome="Stout de Café (Neutro)", teor=6.0, volume=330, tipo="Artesanal", estilo="Stout")
    
    todas_cervejas = [c1, c2, c3, c4, c5]
    mapa_nomes = {c.id: f"{c.nome} ({c.estilo})" for c in todas_cervejas}

    # Usuários
    u1 = User(nome="João (Ama IPA)", email="joao@a.com", senha="123", data_nascimento=date(1990, 1, 1), genero="M") # ID 1
    u2 = User(nome="Maria (Ama Lager)", email="maria@a.com", senha="123", data_nascimento=date(1995, 5, 5), genero="F") # ID 2
    u3 = User(nome="Novo Usuário", email="novo@a.com", senha="123", data_nascimento=date(2000, 1, 1), genero="O") # ID 3
    
    # Avaliações (O Histórico)
    avaliacoes = [
        # João (ID 1) ama IPA (101, 103) e odeia Lager (102)
        Review(id_usuario=u1.id, id_cerveja=101, nota=5, comentario=""), 
        Review(id_usuario=u1.id, id_cerveja=103, nota=4, comentario=""), 
        Review(id_usuario=u1.id, id_cerveja=102, nota=1, comentario=""), 
        
        # Maria (ID 2) ama Lager (102, 104) e odeia IPA (101)
        Review(id_usuario=u2.id, id_cerveja=102, nota=5, comentario=""), 
        Review(id_usuario=u2.id, id_cerveja=104, nota=4, comentario=""), 
        Review(id_usuario=u2.id, id_cerveja=101, nota=1, comentario=""), 
        
        # Votos de popularidade (Stout 105 é popular)
        Review(id_usuario=u1.id, id_cerveja=105, nota=4, comentario=""),
        Review(id_usuario=u2.id, id_cerveja=105, nota=5, comentario=""), 
        Review(id_usuario=u3.id, id_cerveja=105, nota=5, comentario=""), 
    ]
    
    return {
        'cervejas': todas_cervejas,
        'avaliacoes': avaliacoes,
        'usuarios': [u1, u2, u3],
        'mapa_nomes': mapa_nomes
    }

# 2. FUNÇÃO PRINCIPAL DE TESTE

def run_recommender_tests():
    """ Executa e imprime os testes de Filtragem Baseada em Conteúdo. """
    
    data = setup_test_data()
    
    # Mapear os dados para as variáveis
    todas_cervejas = data['cervejas']
    todas_avaliacoes = data['avaliacoes']
    u1, u2, u3 = data['usuarios']
    mapa_nomes = data['mapa_nomes']
    
    # 1. Instanciar o Sistema de Recomendação
    ia = RecommenderSystem(todas_cervejas, todas_avaliacoes)
    
    print("=" * 60)
    print("DEMONSTRAÇÃO DO SISTEMA DE RECOMENDAÇÃO")
    print("=" * 60)

    
    # --- CENÁRIO 1: JOÃO (ID 1 - Amante de IPA) ---
    print("\n--- CENÁRIO 1: Usuário João (ID 1 - Amante de IPA) ---")
    recomendacoes_joao = ia.recommend_by_content(id_usuario=u1.id, top_n=2)
    
    print(f"Preferência Aprendida pela IA: IPA (média de nota alta)")
    print(f"Cervejas já avaliadas: 101 (IPA), 103 (IPA), 102 (Lager), 105 (Stout)")
    
    print("\n✅ Recomendações (Espera-se: Nenhuma IPA não vista, Fallback para Popularidade):")
    if recomendacoes_joao:
        for id in recomendacoes_joao:
            print(f"   - ID {id}: {mapa_nomes.get(id, 'N/A')}")
    else:
        # Nota: João já viu todas as IPAs disponíveis no dataset (101, 103) e as populares (105).
        # A lógica Baseada em Conteúdo só recomenda ITENS NÃO VISTOS do estilo preferido.
        # Ele vai para o Fallback.
        fallback = ia.recommend_popular_beers(top_n=1)
        print(f"   - **Falha na busca por estilo não visto.** Chamando Fallback (Populares):")
        for id in fallback:
             print(f"   - ID {id}: {mapa_nomes.get(id, 'N/A')}")


    # CENÁRIO 2: MARIA (ID 2 - Amante de Lager) 
    print("\n--- CENÁRIO 2: Usuário Maria (ID 2 - Amante de Lager) ---")
    recomendacoes_maria = ia.recommend_by_content(id_usuario=u2.id, top_n=2)
    
    print(f"Preferência Aprendida pela IA: Lager (média de nota alta)")
    print(f"Cervejas já avaliadas: 102 (Lager), 104 (Lager), 101 (IPA), 105 (Stout)")
    
    print("\n✅ Recomendações (Espera-se: Nenhuma Lager não vista, Fallback para Popularidade):")
    if recomendacoes_maria:
        for id in recomendacoes_maria:
            print(f"   - ID {id}: {mapa_nomes.get(id, 'N/A')}")
    else:
        # Nota: Maria já viu todas as Lagers disponíveis (102, 104) e as populares (105).
        # Ela vai para o Fallback.
        fallback = ia.recommend_popular_beers(top_n=1)
        print(f"   - **Falha na busca por estilo não visto.** Chamando Fallback (Populares):")
        for id in fallback:
             print(f"   - ID {id}: {mapa_nomes.get(id, 'N/A')}")


    print("\n--- CENÁRIO 3: Novo Usuário (ID 3 - Cold Start) ---")
    recomendacoes_novo = ia.recommend_by_content(id_usuario=u3.id, top_n=2)
    
    print(f"Preferência Aprendida pela IA: Nenhuma (sem histórico)")
    
    print("\n✅ Recomendações (Espera-se: Popularidade, pois o usuário não tem histórico):")
    for id in recomendacoes_novo:
        print(f"   - ID {id}: {mapa_nomes.get(id, 'N/A')}")

    print("\n" + "=" * 60)
    print("TESTE DE IA CONCLUÍDO COM SUCESSO.")
    print("=" * 60)


if __name__ == '__main__':
    run_recommender_tests()
