import random

def guess_number_game():
    secret_number = random.randint(1, 100)
    attempts = 0

    print("Я загадал число от 1 до 100. Попробуйте угадать!")

    while True:
        user_guess = input("Введите ваше предположение: ")
        if not user_guess.isdigit():
            print("Пожалуйста, введите корректное число.")
            continue

        user_guess = int(user_guess)
        attempts += 1

        if user_guess < secret_number:
            print("Мое число больше.")
        elif user_guess > secret_number:
            print("Мое число меньше.")
        else:
            print(f"Поздравляю! Вы угадали число {secret_number} за {attempts} попыток.")
            break

guess_number_game()