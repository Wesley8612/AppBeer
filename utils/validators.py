from os.path import split
from time import sleep
from datetime import datetime, date
import re


def input_inteiro(mensagem: str) -> int:
    """ Recebe valores str e devolve em inteiro. """
    while True:
        try:
            valor: int = int(input(mensagem))
            return valor
        except ValueError:
            print('Valor inválido! A idade deve conter apenas números. ')
            continue


def email_valido(email: str) -> bool:
    """Valida e-mails com um padrão mais completo (mas ainda simples)."""
    padrao = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(padrao, email) is not None


def senha_valida(senha: str, minimo: int = 8) -> bool:
    """ Verifica se a senha atende aos requisitos mínimos:
    - Ter no mínimo 8 caracteres;
    - Ter pelo menos uma letra maiúscula;
    - Ter pelo menos um número;
    - Ter pelo menos um caractere especial; """
    if len(senha) >= minimo:
        resultado1 = bool(re.search(r'[A-Z]', senha))
        resultado2 = bool(re.search(r'[0-9]', senha))
        resultado3 = bool(re.search(r'[^a-zA-Z0-9]', senha))
        return resultado1 and resultado2 and resultado3
    else:
        return False


def confirmar_entrada(mensagem: str = 'Confirmar?(s/n): ') -> bool:
    entrada: str = input('Deseja realmente executar a ação?(s/n)')
    if entrada == 's' or 'S':
        return True
    elif entrada == 'n' or 'N':
        return False
    else:
        print('Opção inválida!Tente novamente.')
        sleep(2)
        return


def autenticar(email: str, senha: str, usuarios: list) -> bool:
    """Método validador genérico que verifica os dados de login."""
    for usuario in usuarios:
        if usuario.email == email and usuario.senha == senha:
            return True
    return False


def data_nascimento_valida(data_str: str) -> date:
    """Método que recebe uma string do usuário e converte para o formato de data."""
    while True:
        try:
            data = datetime.strptime(data_str, '%d/%m/%Y')
            if data > data.today():
                print('Data inválida!Tente novamente.')
                continue
            else:
                return data
        except ValueError:
            print('Valor inválido! Tente novamente.')
            continue
        except TypeError:
            print('Valor inválido! Tente novamente.')
            continue
        except SyntaxError:
            print('Valor inválido! Tente novamente.')
        except Exception:
            print('Ocorreu um erro desconhecido. Tente novamente.')
