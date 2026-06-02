def check_auth(login: str, password: str):
    # Здесь напишите свой код для проверки условия
    if login == 'admin' and password == 'password':
        # В этом блоке напишите код, который выполнится, если условие True. Используйте result, как в задании выше
        result = 'Добро пожаловать'
    else:
        # В этом блоке напишите код, который выполнится, если условие False. Используйте result, как в задании выше
        result = 'Доступ ограничен'

    return result
