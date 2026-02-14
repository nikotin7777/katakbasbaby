import time,os
def f1():
    print("Введите логин:")
    A = input()
    login.append(A)
    print("Введите пароль:")
    A = input()
    password.append(A)
    chet.append(0)
    print("Вы успешно зарегистрировались.")
    time.sleep(3) 
def f2_1():
    index = login.index(A)
    print(f"Ваш текущий баланс: {chet[index]}")
    time.sleep(3)
def f2_2():
    index = login.index(A)
   
    s = input("Введите сумму для внесения: ")
    
    if s.replace('.', '', 1).isdigit() and float(s) >= 0:
        chet[index] += float(s)
        os.system('cls||clear') 
        print(f"Деньги зачислены на счет. Ваш новый баланс: {chet[index]}")
    else:
        print("Пожалуйста, введите положительное числовое значение.")
    
    time.sleep(3)
    

password = []
login = []
chet = []
os.system('cls||clear')
while True:
    print("Выберите действие:")
    print("1. Зарегистрироваться")
    print("2. Вход")
    print("3. Закрыть")
    choice = input()
    os.system('cls||clear')
    if choice == "1":
        f1()
        os.system('cls||clear')
    elif choice == "2":
        print("Введите логин:")
        A = input()
        print("Введите пароль:")
        B = input()
        os.system('cls||clear')
        if A not in login or B not in password or login.index(A) != password.index(B):
            print("Логин или пароль введены неверно.")
            time.sleep(3)
        else:
            print("Вы успешно вошли.")
            
            while True:
                print("Выберите действие:")
                print("1. Проверить счет")
                print("2. Внести деньги")    
                print("3. Снять деньги")
                print("4. Выйти из аккаунта")
                print("5. Закрыть программу")
                
                choice = input()
                os.system('cls||clear')
                if choice == "1":
                    f2_1()
                    os.system('cls||clear')        
                elif choice == "2":
                    f2_2()
                    os.system('cls||clear') 
                elif choice == "3":
                    index = login.index(A)
                    s = input("Введите сумму для снятия: ")
                    
                    if s.replace('.', '', 1).isdigit() and float(s) >= 0:
                        if float(s) > chet[index]:
                            os.system('cls||clear') 
                            print(f"Недостаточно средств на счете. Ваш текущий баланс: {chet[index]}")
                        else:
                            chet[index] -= float(s)
                            os.system('cls||clear') 
                            print(f"Деньги сняты со счета. Ваш новый баланс: {chet[index]}")
                    else:
                        os.system('cls||clear') 
                        print("Пожалуйста, введите положительное числовое значение.")
                    
                    time.sleep(3)

                elif choice == "4":
                    break

                elif choice == "5":
                    exit()

    elif choice == "3":
        break

print("Программа завершена.")