print("введите число")
answer=int(input())
if answer % 3 ==0 and answer % 5 == 0:
    print("Прыжок и сальто!")
elif answer % 3 == 0:
    print("Прыжок!")
elif answer % 5 == 0:
    print("Сальто!")
else:
    print("Стою на месте")