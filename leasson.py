from typing import List


def validate_email(email: str) -> bool:
    if '@' not in email:
        return False
    domain = email.split('@')[1]
    if '.' not in domain:
        return False
    return True


def validate_password(password: str) -> bool:
    if len(password) < 8:
        return False
    return True


def validate_user(email: str, password: str) -> List:
    errors = []

    if not validate_email(email):
        errors.append('Неправильный email')

    if not validate_password(password):
        errors.append('Неправильный пароль')

    return errors



print(validate_user('user@mail.ru', 'qwerty123'))  
print(validate_user('usermail.ru', '123'))         

