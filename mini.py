import random

num1=(random.randint(1,5))
num2=(random.randint(1,5))
num3=(random.randint(1,5))

print(num1,num2,num3)
if num1 == num2 == num3:
    print("Большая победа!")
elif num1 == num2:
    print("Маленькая победа")
elif num1 == num3:
    print("Маленькая победа")
elif num2 == num3:
    print("Маленькая победа")
else:
    print("Не повезло. Попробуйте ещё раз")
