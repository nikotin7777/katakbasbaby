import random
num = random.randint(1,10)
A=input("Угадайте число")
if A==num:
    print("Вы угадали")
else:
    print("Вы не угадали,попробуйте еще раз")