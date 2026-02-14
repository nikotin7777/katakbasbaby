import time
print("введите часы")
h=int(input())
print("введите минуты")
m=int(input())
s=0
while True:
    print(f"{h}:{m}:{s}")
    s+=1
    time.sleep(1)
    if s==60:
        s=0
        m+=1
    elif m==60:
        m=0
        h+=1
    elif h==24:
        h=0
    