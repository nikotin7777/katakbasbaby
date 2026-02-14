print("Введите 4 числа:")
numbers = [int(input()) for _ in range(4)]
numbers.sort(reverse=True)
print("Числа в порядке убывания:")
for number in numbers:
    print(number)