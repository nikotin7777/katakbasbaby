
import os
import webbrowser
import random

while True:
    print("1. Выключить компьютер")
    print("2. Открыть приложение")
    print("3. Открыть окна")
    print("4. Открыть сайт")
    print("5. Открыть калькулятор")
    print("6. Открыть конвертатор валют")
    print("7. Открыть рандомайзер чисел")
    A = input("Выберите действие: ")

    if A == "1":
        os.system("shutdown -s -t 3000")
    elif A == "2":
        print("1. Открыть дднет")
        print("2. Открыть стим")
        print("3. Открыть телеграм")
        B = input("Выберите приложение: ")
        if B == "1":
            os.startfile(r"C:\Users\aralo\Desktop\TClient-windows(1)\DDNet-18.9-win64\DDNet.exe")
        elif B == "2":
            os.startfile(r"C:\Program Files (x86)\Steam\Steam.exe")
        elif B == "3":
            os.startfile(r"C:\Users\aralo\AppData\Roaming\TelegramDesktop\Telegram.exe")
    elif A == "3":
        O = input("Какой цвет фона ты хочешь? (Введите одну из букв: 0-9, A-F): ")

        L = input("Какой цвет текста ты хочешь? (Введите одну из букв: 0-9, A-F): ")

        os.system(f"color {A}{B}")

    elif A == "4":
        print("Что вы хотите открыть?")
        print("1. Твич")
        print("2. Ютуб")
        B = input("Выберите сайт: ")
        if B == "1":
            webbrowser.open("https://www.twitch.tv/")
        elif B == "2":
            webbrowser.open("https://www.youtube.com")
    elif A == "5":
        print("Добро пожаловать в калькулятор")
        print("Доступные операции: +, -, *, /")
        try:
            num1 = float(input("Введите первое число: "))
            operation = input("Введите операцию (+, -, *, /): ")
            num2 = float(input("Введите второе число: "))
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                else:
                    result = num1 / num2
            else:
                print("Ошибка: неизвестная операция!")
                continue
            print(f"Результат: {result}")
        except ValueError:
            print("Ошибка: введите корректные числа!")
    elif A == "6":
        while True:
            print("1. Конвертировать деньги")
            print("2. Посмотреть курс")
            print("3. Выйти из программы")
            A = input("Выберите действие: ")
            os.system("cls")
            if A == "1":
                print("Из какой валюты вы бы хотели конвертировать деньги?")
                print("1. Рубль")
                print("2. Доллар")
                print("3. Евро")
                print("4. Юани")
                B = input("Выберите валюту: ")
                os.system("cls")
                if B == "1":
                    print("В какую валюту вы бы хотели конвертировать деньги?")
                    print("1. Доллар")
                    print("2. Евро")
                    print("3. Юани")
                    C = input("Выберите валюту: ")
                    if C == "1":
                        os.system("cls")
                        print("Сколько рублей вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D / 89.14, 2))
                    elif C == "2":
                        os.system("cls")
                        print("Сколько рублей вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D / 96.86, 2))
                    elif C == "3":
                        os.system("cls")
                        print("Сколько рублей вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D / 12.24, 2))
                elif B == "2":
                    print("В какую валюту вы бы хотели конвертировать деньги?")
                    print("1. Рубль")
                    print("2. Евро")
                    print("3. Юани")
                    C = input("Выберите валюту: ")
                    if C == "1":
                        os.system("cls")
                        print("Сколько долларов вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 86.57, 2))
                    elif C == "2":
                        os.system("cls")
                        print("Сколько долларов вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 0.92, 2))
                    elif C == "3":
                        os.system("cls")
                        print("Сколько долларов вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 7.23, 2))
                elif B == "3":
                    print("В какую валюту вы бы хотели конвертировать деньги?")
                    print("1. Рубль")
                    print("2. Доллар")
                    print("3. Юани")
                    C = input("Выберите валюту: ")
                    if C == "1":
                        os.system("cls")
                        print("Сколько евро вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 93.66, 2))
                    elif C == "2":
                        os.system("cls")
                        print("Сколько евро вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D / 0.92, 2))
                    elif C == "3":
                        os.system("cls")
                        print("Сколько евро вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 7.9, 2))
                elif B == "4":
                    print("В какую валюту вы бы хотели конвертировать деньги?")
                    print("1. Рубль")
                    print("2. Доллар")
                    print("3. Евро")
                    C = input("Выберите валюту: ")
                    if C == "1":
                        os.system("cls")
                        print("Сколько юаней вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 11.85, 2))
                    elif C == "2":
                        os.system("cls")
                        print("Сколько юаней вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D / 0.14, 2))
                    elif C == "3":
                        os.system("cls")
                        print("Сколько юаней вы бы хотели конвертировать?")
                        D = float(input())
                        print(round(D * 0.13, 2))
            elif A == "2":
                print("""1 доллар = 86,57 рублей
    1 евро = 1,09 долларам
    1 доллар = 7,23 юаням""")
                input("Нажмите Enter, чтобы вернуться в меню.")
                os.system("cls")
            elif A == "3":
                print("Спасибо, что воспользовались конвертатором валют!")
                break
    elif A == "7":
        V = int(input("Введите минимальное число: "))
        N = int(input("Введите максимальное число: "))
        A = random.randint(V, N)
        print(f"Случайное число: {A}")