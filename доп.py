import os

def alpha():
    # Запрос цвета фона
    A = input("Какой цвет фона ты хочешь? (Введите одну из букв: 0-9, A-F): ")
    # Запрос цвета текста
    B = input("Какой цвет текста ты хочешь? (Введите одну из букв: 0-9, A-F): ")

    os.system(f"color {A}{B}")

# Вызов функции
alpha()
    
    

def beta(file):
    with open (file, 'w') as file:
        file.write(
    '''@echo off

    start cmd.exe /k "shutdown -s -t 5000
    ''')
def cod(les):
    if les=="black":
        les="0"
    elif les=="blue":
        les="1"
    elif les=="green":
        les="2"
    elif les=="Dark turquoise":
        les="3"
    elif les=="red":
        les="4"
    elif les=="lilac":
        les="5"
    elif les=="yellow":
        les="6"
    elif les=="white":
        les="7"
    elif les=="gray":
        les="8"
    elif les=="light blue":
        les="9"
    elif les=="light green":
        les="a"
    elif les=="light aqua":
        les="b"
    elif les=="light red":
        les="c"
    elif les=="light purple":
        les="d"
    elif les=="light yellow":
        les="e"
    elif les=="bright white":
        les="f"
    return(les)
  

"""0	Черный
1	Синий
2	Зеленый
3	Темно-бирюзовая
4	Красный
5	Лиловая
6	Желтый
7	Белый
8	Серый
9	Светло-синий
a	Светло-зеленый
б	Легкий аква
c	Светло-красный
d	Светло-фиолетовый
e	Светло-желтый
f	Ярко-белый"""