from time import sleep
from datetime import datetime, date
import re


def input_integer(message: str) -> int:
    """ Recebe valores str e devolve em inteiro. """

    while True:
        try:
            value: int = int(input(message))
            return value

        except ValueError:
            print('Valor inválido! O valor deve conter apenas números.')
            continue


def valid_email(email: str) -> bool:
    """Valida e-mails com um padrão mais completo (mas ainda simples)."""

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


def valid_password(password: str, minimum: int = 8) -> bool:
    """
    Verifica se a senha atende aos requisitos mínimos:
    - Ter no mínimo 8 caracteres;
    - Ter pelo menos uma letra maiúscula;
    - Ter pelo menos um número;
    - Ter pelo menos um caractere especial;
    """

    if len(password) >= minimum:

        result1 = bool(re.search(r'[A-Z]', password))
        result2 = bool(re.search(r'[0-9]', password))
        result3 = bool(re.search(r'[^a-zA-Z0-9]', password))

        return result1 and result2 and result3

    return False


def confirm_input(message: str = 'Confirmar? (s/n): ') -> bool:

    while True:

        entry: str = input(message).strip().lower()

        if entry == 's':
            return True

        elif entry == 'n':
            return False

        else:
            print('Opção inválida! Tente novamente.')
            sleep(2)


def authenticate(email: str, password: str, users: list) -> bool:
    """Método validador genérico que verifica os dados de login."""

    for user in users:

        if user.email == email and user.password == password:
            return True

    return False


def valid_birth_date(date_str: str) -> date:
    """Método que recebe uma string do usuário e converte para o formato de data."""

    while True:

        try:
            birth_date = datetime.strptime(date_str, '%d/%m/%Y').date()

            if birth_date > date.today():
                print('Data inválida! Tente novamente.')
                continue

            return birth_date

        except ValueError:
            print('Valor inválido! Tente novamente.')
            continue

        except Exception:
            print('Ocorreu um erro desconhecido. Tente novamente.')
            continue
