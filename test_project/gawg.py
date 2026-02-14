import random
secret_number=""
secret_number=random.randint(1, 20)

for i in range(3):

    guess=int(input("Напишите число "))
    
    if guess == secret_number:
        print("Поздравляем! Вы угадали!")
        break

    elif guess < secret_number:
        print("Больше!")

    elif guess > secret_number:
        print("Меньше!")

