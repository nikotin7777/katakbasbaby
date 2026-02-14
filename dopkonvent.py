import os
while True:
    print("1.конвертировать деньги")
    print("2.посмотреть курс")
    print("3.Выйти из програмы")
    A=input()
    os.system("cls")
    if A=="1":
        print("из какой валюты вы бы хотели конвертировать деньги")
        print("1.рубль")
        print("2.доллар")
        print("3.евро")
        print("4.юани")
        B=input()
        os.system("cls")
        if B=="1" :
            print("В какую валюту вы бы хотели конвертировать деньги")
            print("1.доллар")
            print("2.евро")
            print("3.юани")
            C=input()
            if C=="1":
                os.system("cls")
                print("сколько рублей вы бы хотели конвертировать")
                D=int(input())
                print(round(D/89.14, 2))
            if C=="2":
                os.system("cls")
                print("сколько рублей вы бы хотели конвертировать")
                D=int(input())
                print(round(D/96.86, 2))
            if C=="3":
                os.system("cls")
                print("сколько рублей вы бы хотели конвертировать")
                D=int(input())
                print(round(D/12.24, 2))
            
        if B=="2":
            print("В какую валюту вы бы хотели конвертировать деньги")        
            print("1.рубль")
            print("2.евро")
            print("3.юани")
            С=input()
            if С=="1":
                os.system("cls")
                print("сколько долларов вы бы хотели конвертировать")
                D=int(input())
                print(round(D*86.57 , 2))
            if С=="2":
                os.system("cls")
                print("сколько долларов вы бы хотели конвертировать") 
                D=int(input())
                print(round(D*0.92, 2))
            if С=="3":
                os.system("cls")
                print("сколько долларов вы бы хотели конвертировать")
                D=int(input())
                print(round(D*7.23, 2))
        
        if B=="3":
            print("В какую валюту вы бы хотели конвертировать деньги")
            print("1.рубль")
            print("2.доллар")
            print("3.юани")
            C=input()
            if C=="1":
                os.system("cls")
                print("сколько евро вы бы хотели конвертировать")
                D=int(input())
                print(round(D*93.66 , 2))
            if C=="2":
                os.system("cls")
                print("сколько евро вы бы хотели конвертировать") 
                D=int(input())
                print(round(D/0.92 , 2))
            if C=="3":
                os.system("cls")
                print("сколько евро вы бы хотели конвертировать")
                D=int(input())
                print(round(D*7.9, 2))

        if B=="4":
            print("В какую валюту вы бы хотели конвертировать деньги")
            print("1.рубль")
            print("2.доллар")
            print("3.евро")
            C=input()
            if C=="1":
                os.system("cls")
                print("сколько юаней вы бы хотели конвертировать")
                D=int(input())
                print(round(D*11.85 , 2))
            if C=="2":
                os.system("cls")
                print("сколько юаней вы бы хотели конвертировать") 
                D=int(input())
                print(round(D/0.14 , 2))
            if C=="3":
                os.system("cls")
                print("сколько юаней вы бы хотели конвертировать")
                D=int(input())
                print(round(D*0.13, 2))
        
    if A=="2":
        print("""1 доллар = 86,57 рублей
1 евро = 1,09 долларам
1 доллар = 7,23 юаням   """)
    input("Пожалуйста нажмите Enter чтобы вернутся обратно в меню ")
    os.system("cls||clear")
    if A=="3":
        print("спасибо что воспользовались конвертатором валют")
        break