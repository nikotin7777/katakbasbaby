s=input("введите секунды")
m=input("введите минуты")
h=input("введите часы")
s=int (s)
m=int (m)
h=int (h)
s=m*60+s+h*3600
print(s)