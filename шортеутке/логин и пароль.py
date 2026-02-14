import time
logins = ['petux', 'kurica', 'capa', 'ptica', 'car']
passwords = ['1243', '7643', '7845', '9254', '0124']
k = 5
while True :
    print('Введите логин.')
    l = input()
    print('Введите пароль.')
    p = input()
    if l not in logins or p not in passwords or logins.index(l) != passwords.index(p):
        print(f'Неправильно. Попробуйте через {k} секунд.')
        time.sleep(k)
        k*=2
    else: 
        print('Вы вошли.')
        break