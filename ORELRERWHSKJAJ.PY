import random
user_score=0 
computer_score=0
while True:
    A=random.choice(["орёл", "решка"])
    answer=input("Выберите орел или решка ").lower()
    if answer==A:
        print("+1 победа")
        user_score +=1
    else:
        print("-1 победа")
        computer_score +=1

    if user_score == 3 :
        print("Ты победил в 3 рандах")
        break
    elif computer_score == 3 :
        print("Ты проиграл в 3 рандах")
        print(f"ваш счет{user_score},счет компьютера{computer_score}")
        break