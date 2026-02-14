import random
A=random.randint(0,10)
answer=input("Как ты думаешь, это чётное число или нечётное? (введи 'чёт' или 'нечёт')" )
if A % 2 == 0:
    A="чёт"
else:
    A="нечёт"
if A==answer:
    print("ты угадал")
else:
    print("ты не угадал")