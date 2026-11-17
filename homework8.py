import logging
def login(username, password):
    theUsername = 'foldon20'
    thePassword = 'LjtOOn63f'
    try:
        assert username == theUsername, "неправильне ім'я або пароль!"
        assert password == thePassword, "неправильне ім'я або пароль!"
    except AssertionError as error:
        print('На жаль помилка:', error)
    else:
        print('Вхід успішний! :) Гарного вечора чи дня!')

usernameInput = str(input('Введіть ім`я: '))
passwordInput = str(input('Введіть пароль: '))
login(usernameInput, passwordInput)