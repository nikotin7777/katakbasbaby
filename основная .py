import os
from доп import alpha
from доп import beta

print("1.Выключить компьютер")
print("2.запустить консоль") 
A=input()
if A=='1':
    beta('popepa.bat')
    os.system("popepa.bat")

elif A=="2":
    alpha("popepa.bat")
    print("сколько окон вы хотели бы открыть")
    B=input()
    for i in range(int(B)):
        os.system("popepa.bat")