import time,os 

def get_number():
    while True:
        user_input = input("Введите число: ")
        try:
            # Попытка преобразовать строку в число (целое или дробное)
            s = float(user_input) if '.' in user_input else int(user_input)
            return s
        except ValueError:
            print("Это не число. Попробуйте снова.")

balance = 1000
os.system('cls||clear')
print("Добро пожаловать в банкомат")
while True:
    print("Выберите действие:")
    print("1. Проверить баланс")
    print("2. Внести деньги")
    print("3. Снять деньги")
    print("4. Выйти")
    
    choice = input()
    os.system('cls||clear')
    if choice == "1":
        print(f"Ваш баланс: {balance} рублей")
        time.sleep(3)
        os.system('cls||clear')
    elif choice == "2":
        print("Какую сумму вы хотели бы внести?")
        s = get_number()  # Используем функцию для получения числа
        
        while s < 0:
            print("Нельзя внести отрицательную сумму, попробуйте снова.")
            s = get_number()
        
        balance += s
        print("Деньги зачислены на счет.")
        time.sleep(3)
        os.system('cls||clear')
    elif choice == "3":
        print("Какую сумму вы хотели бы снять?")
        s = get_number()  # Используем функцию для получения числа
        
        if s <= balance:
            while s < 0:
                print("Нельзя снять отрицательную сумму, попробуйте снова.")
                s = get_number()
            
            balance -= s
            print("Деньги сняты со счета.")
            time.sleep(3)
            os.system('cls||clear')
        else:
            print('Недостаточно средств на счете.')
            time.sleep(3)

    elif choice == "4":
        print("Спасибо, что воспользовались нашим банкоматом. Удачи!")
        time.sleep(3)
        os.system('cls||clear')
        break

    else:
        print("Неверный выбор, попробуйте снова.")
        time.sleep(1)
        os.system('cls||clear')