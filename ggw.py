import os
def planeti(oshibka):
    os.system("cls||clear")
    print("Сколько планет в Солнечной системе?")
    print("Варианты ответа")
    print("1. 8 ")
    print("2. 7 ")
    print("3. 9 ")
    A=int(input())
    if A==1:
        print("Ответ верный")
    elif A==2:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1

    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)

def reki(oshibka):
    os.system("cls||clear")
    print("Какая самая длинная река в мире?")
    print("Варианты ответа")
    print("1.Амазонка")
    print("2.Нил")
    print("3.Янцзы")
    A=int(input())

    if A==1:
        print("Ответ верный")
    elif A==2:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)


def voyna(oshibka):
    os.system("cls||clear")
    print("В каком году началась Вторая мировая война?")
    print("Варианты ответа ")
    print("1. 1941 ")
    print("2. 1939 ")
    print("3. 1945 ")
    A=int(input())
    
    if A==1:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    elif A==2:
        print("ответь верный")
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)

def prisedents(oshibka):
    os.system("cls||clear")
    print("Кто был первым президентом США?")
    print("Варианты ответа ")
    print("1. Томас Джефферсон ")
    print("2. Джордж Вашингтон ")
    print("3. Авраам Линкольн ")
    A=int(input())

    if A==1:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    elif A==2:
        print("Ответ верный")
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)
    

def kosmos(oshibka):
    os.system("cls||clear")
    print("Как звали первого человека в космосе?")
    print("Варианты ответа ")
    print("1. Юрий Гагарин ")
    print("2. Нил Армстронг ")
    print("3. Джон Гленн ")
    A=int(input())

    if A==1:
        print("Ответ верный")
    elif A==2:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)

def strani(oshibka):
    os.system("cls||clear")
    print("Какая страна является самой большой по площади?")
    print("Варианты ответа ")
    print("1. Канада ")
    print("2. Россия ")
    print("3. Китай ")
    A=int(input())

    if A==1:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    elif A==2:
        print("Ответ верный")
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 2")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)

def stolica(oshibka):
    os.system("cls||clear")
    print("Какой город является столицей Франции?")
    print("Варианты ответа ")
    print("1. Париж ")
    print("2. Берлин ")
    print("3. Рим ")
    A=int(input())

    if A==1:
        print("Ответ верный")
    elif A==2:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    elif A==3:
        print("Ответ неверный , Правильный ответ под номером 1")
        oshibka+=1
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)

def futbol(oshibka):
    os.system("cls||clear")
    print("Сколько игроков в футбольной команде?")
    print("Варианты ответа ")
    print("1.10")
    print("2.12")
    print("3.11")
    A=int(input())

    if A==1:
        print("Ответ неверный , Правильный ответ под номером 3")
        oshibka+=1
    elif A==2:
        print("Ответ неверный , Правильный ответ под номером 3")
        oshibka+=1
    elif A==3:
        print("Ответ верный")
    input("Нажмите ентер чтобы продолжить")
    return (oshibka)


oshibka=0

oshibka = planeti(oshibka)
oshibka = reki(oshibka)
oshibka = voyna(oshibka)
oshibka = prisedents(oshibka)
oshibka = kosmos(oshibka)
oshibka = strani(oshibka)
oshibka = stolica(oshibka)
oshibka = futbol(oshibka)
os.system("cls||clear")
if oshibka>2:
    print("ха-ха-ха лох ты проиграл ")
print(f"{oshibka} ошибки")