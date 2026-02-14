import random
simvol=int(input("Сколько символов в пароле вы бы хотели "))
parol="qazwsxedcrfvtgbyhnmjuik,.lop;/'[]1234567890"
gotovparol=""
for i in range(simvol):
    gotovparol+=random.choice(parol)
print(gotovparol)