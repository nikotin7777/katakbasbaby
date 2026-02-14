import random
user_score=0
computer_score=0

while True:
    number1=random.randint(1,20)
    znak=random.choice(["+","-"])
    number2=random.randint(1,20)

    print(f"{number1} {znak} {number2}")
    answer=int(input("Сложи числа"))

    if znak == "-":
        rez=number1 - number2 
    elif znak == "+":
        rez=number1 + number2
    if answer==rez:
        print("+1 очко")
        user_score +=1
    else:
        print("+1 очко компьютеру")
        computer_score +=1
    if user_score == 5 :
        print("Ты победил")
        break
    elif computer_score == 5 :
        print("Ты проиграл")
        break

print(f"ваш счет{user_score },счет компьютера{computer_score }")