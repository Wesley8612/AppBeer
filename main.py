from typing import List
from time import sleep

from models.beer import Beer

LOGO: str = ' AppBeer '

cervejas: List[Beer] = []

def main() -> None:
    menu()

def menu() -> None:
    while True:
        print(f'{LOGO:=^31}')
        print('=' * 31)
        print('Menu ')
        print('1 - Cadastrar Cerveja')
        print('2 - Deletar Cerveja ')
        print('3 - Editar cadastro de Cerveja ')
        print('4 - Consultar Cerveja')
        print('5 - Mostrar listagem')
        print('6 - Sair')
        print('Digite uma opção: ')

        try:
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
                print('Obrigado por usar o AppBeer!')
                sleep(3)
                exit(0)
            else:
                print('Opção inválida!Tente novamente.')
                sleep(2)
        except ValueError:
                print('Opção inválida!Tente novamente!')
                sleep(2)

def cadastrar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('     Cadastro de Ceveja')
    print('=' * 31)

    nome: str = input('Informe o nome da cerveja: ')
    while True:
        try:
            teor: float = float(input('Informe o teor alcólico da cerveja (apenas números): ')).strip()
            break
        except ValueError:
            print('Valor inválido! Informe apenas números')

    while True:
        try:
            volume: int = int(input('Informe o volume da cerveja (em ml):')).strip()
            break
        except ValueError:
            print('Valor inválido! Informe apenas números!')

    tipo: str = input('Informe o tipo de cerveja (artesanal ou comum): ').strip()
    estilo: str = input('Informe o estilo da cerveja (Lager, Pale Ale, IPA, etc): ').strip()

    cerveja: Beer = Beer(nome, teor, volume, tipo, estilo)

    cervejas.append(cerveja)

    print(f"A Cerveja '{cerveja.nome}' foi cadastrada com Sucesso!")
    sleep(3)
    menu()

def deletar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('        Deletar Cerveja')
    print('=' * 31)


    if len(cervejas) > 0:
        try:
            delete: int = int(input('Informe o código da Cerveja a ser deletada (Apenas números): ')).strip()
        except ValueError:
            print('Código inválido! Tente novamente.')
            deletar_cerveja()

        for cerveja in cervejas:
            if cerveja.codigo == delete:
                cervejas.remove(cerveja)
                print(f"A cerveja de código '{delete}' foi removida com sucesso!")
                sleep(3)
                menu()
            else:
                print(f"Nenhuma cerveja com código '{delete}' foi encontrada. Tente novamente.")
                sleep(3)
                deletar_cerveja()
    else:
        print('Não existem cervejas cadastradas!')
        sleep(2)
        menu()

def editar_cerveja() -> None: #Ler novamente a função e entender
    print(f'{LOGO:=^31}')
    print('        Editar Cerveja')
    print('=' * 31)

    if len(cervejas) == 0:
        print('Não existem cervejas cadastradas!')
        sleep(2)
        menu()

    while True:
        codigo_str = input('Informe o código da cerveja a ser editada: ').strip()
        if codigo_str.isdigit():
            edita: int = int(codigo_str)
            encontrou_cerveja = False
            for cerveja in cervejas:
                if cerveja.codigo == edita:
                    menu_edicao(cerveja)
                    encontrou_cerveja = True
                    break
            if encontrou_cerveja:
                return menu()
            else:
                print(f"Cerveja com o código '{edita}' não encontrado.")
                sleep(2)
                editar_cerveja()
                continue

        else:
            print('O código deve conter apenas números!Tente novamente!')
            sleep(2)
            editar_cerveja()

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
            opcao = int(input('Digite a opção desejada: ')).strip()
        except ValueError:
            print('Opção inválida!')
            continue

        if opcao == 1:
            novo_nome: str = input('Digite o novo nome: ').strip()
            cerveja.nome = novo_nome
        elif opcao == 2:
            try:
                novo_teor: int = int(input('Digite o novo teor alcoólico: ')).strip()
                cerveja.teor = novo_teor
            except ValueError:
                print('Valor inválido!')
                continue
        elif opcao == 3:
            try:
                novo_volume: int = int(input('Digite o novo volume: ')).strip()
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
            print('Voltando ao menu principal...')
            sleep(2)
            return
        else:
            print('Opção inválida!')
            continue

        print('Cerveja atualizada com sucesso!')
        sleep(2)

    for cerveja in cervejas:
        if cerveja.codigo == edita:
            menu_edicao(cerveja)
            return menu()

def consultar_cerveja() -> None:
    print(f'{LOGO:=^31}')
    print('     Consulta de Cerveja')
    print('=' * 31)

    if len(cervejas) > 0:
        while True:
            try:
                consulta: int = int(input('Informe o código da Cerveja desejada (apenas números): ')).strip()
                break
            except ValueError:
                print('Código Inválido! Tente novamente.')
                sleep(2)
                consultar_cerveja()

        for cerveja in cervejas:
            if cerveja.codigo == consulta:
                print('Cerveja encontrada!')
                print(cerveja)
                sleep(3)
                menu()

        print(f"Nenhuma cerveja com o código '{consulta}' foi encontrada.")
        sleep(3)
        menu()
    else:
        print('Não há cervejas cadastradas!')
        sleep(3)
        menu()

    return

def mostrar_listagem() -> None:
    print(f'{LOGO:=^31}')
    print('Listagem de Cervejas cadastradas')
    print('=' * 31)

    if len(cervejas) > 0:
        for cerveja in cervejas: # Se não usar o for, vai mostar só o endereço de memória
            print(cerveja)
            print('--------------------')

        sleep(3)
        menu()
    else:
        print('Não existem cervejas cadastradas!')
        sleep(3)
        menu()

if __name__ == '__main__':
    main()
