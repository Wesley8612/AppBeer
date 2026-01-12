import sys
from typing import List, Callable, Dict, Any
from time import sleep
from datetime import date

from AppBeerPy.models.beer import Beer
from AppBeerPy.models.user import User
from AppBeerPy.models.reviews import Review
from AppBeerPy.services.recommender_system import RecommenderSystem
from AppBeerPy.services.beer_service import BeerService

LOGO: str = ' AppBeer '

cervejas: List[Beer] = []
usuarios: List[User] = []
avaliacoes: List[Review] = []

# Contador global para o ID ÚNICO da Cerveja (Chave da IA)
cerveja_id_counter: int = 1 

# FUNÇÕES DE SIMULAÇÃO DE DADOS

def simular_dados_iniciais():
    """ Cria um conjunto de dados para testar a IA. """
    global cervejas, usuarios, avaliacoes

    try:
        print("Simulando dados iniciais para o Sistema de Recomendação...")

        # Reset de contadores (IDs previsíveis para testes)
        Beer.contador = 1
        User.contador = 1

        # ----------------------------------------------------
        # 1. CERVEJAS
        # ----------------------------------------------------
        c1 = Beer(id_cerveja=101, nome="Super-Amarga IPA", teor=7.0, volume=473, tipo="Artesanal", estilo="IPA")
        c2 = Beer(id_cerveja=102, nome="Refrescante Lager", teor=4.5, volume=355, tipo="Comum", estilo="Lager")
        c3 = Beer(id_cerveja=103, nome="Lupulada Session IPA", teor=4.0, volume=500, tipo="Artesanal", estilo="IPA")
        c4 = Beer(id_cerveja=104, nome="Pilsen Leve", teor=4.0, volume=355, tipo="Comum", estilo="Lager")
        c5 = Beer(id_cerveja=105, nome="Stout de Café (Neutro)", teor=6.0, volume=330, tipo="Artesanal", estilo="Stout")

        cervejas.extend([c1, c2, c3, c4, c5])

        # ----------------------------------------------------
        # 2. USUÁRIOS
        # ----------------------------------------------------
        u1 = User(
            nome="João (Ama IPA)",
            email="joao@a.com",
            senha="123",
            data_nascimento=date(1990, 1, 1),
            genero="M"
        )

        u2 = User(
            nome="Maria (Ama Lager)",
            email="maria@a.com",
            senha="123",
            data_nascimento=date(1995, 5, 5),
            genero="F"
        )

        u3 = User(
            nome="Novo Usuário (Cold Start)",
            email="novo@a.com",
            senha="123",
            data_nascimento=date(2000, 1, 1),
            genero="O"
        )

        usuarios.extend([u1, u2, u3])

        # ----------------------------------------------------
        # 3. AVALIAÇÕES (HISTÓRICO DA IA)
        # ----------------------------------------------------
        # João (u1) gosta de IPA, não gosta de Lager
        avaliacoes.append(Review(id_usuario=u1.id, id_cerveja=c1.id, nota=5, comentario="Melhor IPA!"))
        avaliacoes.append(Review(id_usuario=u1.id, id_cerveja=c3.id, nota=4, comentario="Boa, mas suave."))
        avaliacoes.append(Review(id_usuario=u1.id, id_cerveja=c2.id, nota=1, comentario="Muito leve, não gostei."))

        # Maria (u2) gosta de Lager, não gosta de IPA
        avaliacoes.append(Review(id_usuario=u2.id, id_cerveja=c2.id, nota=5, comentario="Perfeita para o verão!"))
        avaliacoes.append(Review(id_usuario=u2.id, id_cerveja=c4.id, nota=4, comentario="Leve e fácil de beber."))
        avaliacoes.append(Review(id_usuario=u2.id, id_cerveja=c1.id, nota=1, comentario="Muito amarga para mim."))

        # Avaliações de popularidade (Stout - ID 105)
        avaliacoes.append(Review(id_usuario=u3.id, id_cerveja=c5.id, nota=5, comentario="Nota 5 para essa Stout"))
        avaliacoes.append(Review(id_usuario=u2.id, id_cerveja=c5.id, nota=4, comentario="Stout ok."))
        avaliacoes.append(Review(id_usuario=u1.id, id_cerveja=c5.id, nota=4, comentario="Stout ok."))

        print("Dados simulados carregados.")

        sleep(1)

    except KeyboardInterrupt:
        print("\n[INFO] Execução interrompida externamente (VS Code / sistema).")
        sys.exit(0)



# =========================================================================
# FUNÇÕES DE INTEGRAÇÃO COM A IA
# =========================================================================

def mostrar_listagem_simples(lista_cervejas: List[Beer]) -> str:
    """ Uma listagem simplificada (ID, Nome, Estilo) para o menu de Avaliação. """
    print("\n--- Cervejas Disponíveis ---")
    if not lista_cervejas:
        return "Nenhuma cerveja cadastrada."
        
    output = ""
    for cerveja in lista_cervejas:
        output += f"ID: {cerveja.id} | Nome: {cerveja.nome} | Estilo: {cerveja.estilo}\n"
    return output

def login_usuario() -> User | None:
    """ Função simplificada para selecionar o usuário pelo ID. """
    print("\n--- Login de Usuário ---")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return None
    
    for user in usuarios:
        print(f"ID: {user.id} - Nome: {user.nome}")
        
    try:
        user_id = int(input("Digite o ID do usuário para logar: "))
        user_encontrado = next((u for u in usuarios if u.id == user_id), None)
        
        if user_encontrado:
            print(f"Logado como: {user_encontrado.nome}")
            return user_encontrado
        else:
            print("ID de usuário inválido.")
            return None
    except ValueError:
        print("Entrada inválida.")
        return None

def demonstrar_recomendacao_ia():
    """ Lógica para inicializar a IA, gerar a recomendação e exibir. """
    
    user_logado = login_usuario()
    if user_logado is None:
        return
        
    # 1. Instanciar o Sistema de Recomendação
    sistema_ia = RecommenderSystem(todas_cervejas=cervejas, todas_avaliacoes=avaliacoes)

    # 2. Chamar o Algoritmo de Filtragem Baseada em Conteúdo
    print(f"\n--- IA: Recomendação Personalizada para {user_logado.nome} ---")
    recomendacoes_ids = sistema_ia.recommend_by_content(id_usuario=user_logado.id, top_n=3)
    
    # 3. Se a IA falhar (Cold Start ou sem opções), chama o Fallback
    if not recomendacoes_ids:
        print("A IA não encontrou recomendações personalizadas. Chamando Fallback (Populares):")
        recomendacoes_ids = sistema_ia.recommend_popular_beers(top_n=3)
        
    print("\n✅ Cervejas Recomendadas: ")
    for idx, beer_id in enumerate(recomendacoes_ids):
        # Consulta o objeto cerveja para obter nome e estilo (visualização)
        cerveja_recomendada = next((c for c in cervejas if c.id == beer_id), None)
        
        if cerveja_recomendada:
            print(f"  {idx + 1}. {cerveja_recomendada.nome} (Estilo: {cerveja_recomendada.estilo})")
        else:
            print(f"  {idx + 1}. Cerveja com ID {beer_id} (Detalhes não encontrados).")
            
    # Demonstração do porquê
    if user_logado.id == 1:
        print("\n* Explicação: A IA viu que você ama IPA e recomendou cervejas desse estilo que você não viu.")
    elif user_logado.id == 2:
        print("\n* Explicação: A IA viu que você ama Lager e recomendou cervejas desse estilo que você não viu.")
    elif user_logado.id == 3:
        print("\n* Explicação: Você não tem histórico (Cold Start). A IA usou as mais Populares (Stout de Café).")

    sleep(5)

def menu_usuario_ia() -> None:
    """ Menu para as funcionalidades dos usuários e demonstração da IA """
    
    while True:
        print(f'{LOGO:=^31}')
        print('== MÓDULO DE USUÁRIOS/IA ==')
        print('1 - Ver Usuários Cadastrados')
        print('2 - Logar e Avaliar Cerveja')
        print('3 - Gerar Recomendação (IA) ') 
        print('4 - Voltar ao Menu Principal')

        try:
            opcao: int = int(input('Digite uma opção: '))

            if opcao == 1:
                for user in usuarios:
                    print(user)
                    print('-' * 20)
                sleep(3)
                
            elif opcao == 2:
                user_logado = login_usuario()
                if user_logado:
                    # A função avaliar_cerveja (em User) usa a lista cervejas e a função de listagem
                    user_logado.avaliar_cerveja(cervejas, mostrar_listagem_simples)
                    
            elif opcao == 3:
                demonstrar_recomendacao_ia()
                
            elif opcao == 4:
                return
            else:
                print('Opção inválida!')
                sleep(2)
        except ValueError:
            print('Opção inválida!')
            sleep(2)

# FUNÇÕES DO MENU PRINCIPAL (GERENCIAMENTO DE ITENS)

def menu() -> None:
    while True:
        try:
            print(f'{LOGO:=^31}')
            print('=' * 31)
            print('Menu ')
            print('1 - Cadastrar Cerveja')
            print('2 - Deletar Cerveja ')
            print('3 - Editar cadastro de Cerveja ')
            print('4 - Consultar Cerveja')
            print('5 - Mostrar listagem')
            print('6 - Módulo de Usuário/IA')
            print('7 - Sair')
            print('Digite uma opção: ', end='')

            opcao: int = int(input())

            if opcao == 1:
                cadastrar_cerveja()

            elif opcao == 2:
                deletar_cerveja()

            elif opcao == 3:
                editar_cerveja()

            elif opcao == 4:
                consultar_cerveja()

            elif opcao == 5:
                mostrar_listagem()

            elif opcao == 6:
                menu_usuario_ia()

            elif opcao == 7:
                print('Obrigado por usar o AppBeer!')
                sleep(2)
                break

            else:
                print('Opção inválida! Tente novamente.')
                sleep(2)

        except ValueError:
            print('Entrada inválida! Digite apenas números.')
            sleep(2)

        except KeyboardInterrupt:
            print('\n[INFO] Execução interrompida externamente.')
            print('Encerrando o AppBeer com segurança...')
            sleep(1)
            break

def cadastrar_cerveja() -> None:
    global cerveja_id_counter

    print(f'{LOGO:=^31}')
    print('     Cadastro de Ceveja')
    print('=' * 31)

    while True:
        nome: str = input('Informe o nome da cerveja: ').strip()
        if nome == '':
            print('O preenchimento do nome é obrigatório!')
            sleep(2)
        else:
            break
    
    while True:
        try:
            teor: float = float(input('Informe o teor alcólico da cerveja: ').strip())
            break
        except ValueError:
            print('Digite apenas números!')

    while True:
        try:
            volume: float = float(input('Informe o volume da cerveja (em ml): ').strip())
            break
        except ValueError:
            print('Digite apenas números!')
            sleep(2)

    while True:
        tipo: str = input('Informe o tipo de cerveja (Artesanal ou Comum): ').strip().lower()
        
        if tipo == '':
            print('O preenchimento do tipo é obrigatório!')
            sleep(2)
            continue
        
        if tipo not in ('artesanal', 'comum'):
            print('O tipo deve ser "Artesanal" ou "Comum!"')
            sleep(2)
            continue
        break

    while True:
        estilo: str = input('Informe o estilo da cerveja (Lager, Pale Ale, IPA, etc): ').strip()
        if estilo == '':
            print('O preenchimento do estilo é obrigatório!')
            sleep(2)
        else:
            break

    # CRUCIAL: Passando o ID ÚNICO (chave da IA)
    cerveja: Beer = Beer(
        id_cerveja=cerveja_id_counter, 
        nome=nome, 
        teor=teor, 
        volume=volume, 
        tipo=tipo, 
        estilo=estilo
    )

    cerveja_id_counter += 1 # Incrementa o ID
    cervejas.append(cerveja)

    print(f"A Cerveja '{cerveja.nome}' (ID: {cerveja.id}) foi cadastrada com Sucesso!")
    sleep(3)


def deletar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('        Deletar Cerveja')
    print('=' * 31)

    if len(cervejas) > 0:
        try:
            # Pedir pelo ID
            delete_id: int = int(input('Informe o ID da Cerveja a ser deletada: ').strip())
        except ValueError:
            print('ID inválido! Tente novamente.')
            sleep(2)
            return

        # Busca pelo ID
        cerveja_a_remover = next((c for c in cervejas if c.id == delete_id), None)
        
        if cerveja_a_remover:
            cervejas.remove(cerveja_a_remover)
            print(f"A cerveja de ID '{delete_id}' foi removida com sucesso!")
        else:
            print(f"Nenhuma cerveja com ID '{delete_id}' foi encontrada. Tente novamente.")
        sleep(3)
    else:
        print('Não existem cervejas cadastradas!')
        sleep(2)


def editar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('        Editar Cerveja')
    print('=' * 31)

    if len(cervejas) == 0:
        print('Não existem cervejas cadastradas!')
        sleep(2)
        return

    while True:
        try:
            edita_id: int = int(input('Informe o ID da cerveja a ser editada: ').strip())
        except ValueError:
            print('O ID deve conter apenas números! Tente novamente!')
            sleep(2)
            continue
            
        cerveja_para_editar = next((c for c in cervejas if c.id == edita_id), None)
        
        if cerveja_para_editar:
            menu_edicao(cerveja_para_editar)
            return
        else:
            print(f"Cerveja com o ID '{edita_id}' não encontrado.")
            sleep(2)
            return


def menu_edicao(cerveja: Beer) -> None:
    while True:
        print('O que deseja mudar?')
        print('1 - Nome')
        print('2 - Teor alcoólico')
        print('3 - Volume')
        print('4 - Tipo')
        print('5 - Estilo')
        print('6 - Voltar ao menu anterior')
        print('Digite a opção: ')


        try:
            opcao = int(input('Digite a opção desejada: ').strip())
        except ValueError:
            print('Opção inválida!')
            continue

        if opcao == 1:
            novo_nome: str = input('Digite o novo nome: ').strip()
            cerveja.nome = novo_nome
        elif opcao == 2:
            try:
                novo_teor: float = float(input('Digite o novo teor alcoólico: ').strip())
                cerveja.teor = novo_teor
            except ValueError:
                print('Valor inválido!')
                continue
        elif opcao == 3:
            try:
                novo_volume: int = int(input('Digite o novo volume: ').strip())
                cerveja.volume = novo_volume
            except ValueError:
                print('Valor inválido!')
                continue
        elif opcao == 4:
            novo_tipo: str = input('Digite o novo tipo: ').strip()
            cerveja.tipo = novo_tipo
        elif opcao == 5:
            novo_estilo: str = input('Digite o novo estilo: ').strip()
            cerveja.estilo = novo_estilo
        elif opcao == 6:
            print('Voltando ao menu anterior...')
            sleep(1)
            return
        else:
            print('Opção inválida!')
            continue

        print('Cerveja atualizada com sucesso!')
        sleep(1)


def consultar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('     Consulta de Cerveja')
    print('=' * 31)

    if len(cervejas) > 0:
        while True:
            try:
                consulta_id: int = int(input('Informe o ID da Cerveja desejada (apenas números): ').strip())
                break
            except ValueError:
                print('ID Inválido! Tente novamente.')
                sleep(2)
        
        cerveja_encontrada = next((c for c in cervejas if c.id == consulta_id), None)

        if cerveja_encontrada:
            print('Cerveja encontrada!')
            print(cerveja_encontrada)
        else:
            print(f"Nenhuma cerveja com o ID '{consulta_id}' foi encontrada.")

        sleep(3)
    else:
        print('Não há cervejas cadastradas!')
        sleep(3)


def mostrar_listagem(cervejas: List[Beer]) -> None:
    print('=========== AppBeer ===========')
    print('Listagem de Cervejas cadastradas')
    print('=' * 31)

    if not cervejas:
        print('Nenhuma cerveja cadastrada.')
        return

    for cerveja in cervejas:
        print(cerveja)
        print('--------------------')

if __name__ == '__main__':
    # carrega os dados de teste para a IA
    simular_dados_iniciais()
    menu()
