import time 
print("введите часы")
h=int(input())
print("введите минуты")
m=int(input())
print("введите секунды")
s=int(input())
while True:
    print(f"{h}:{m}:{s}")
    s-=1
    time.sleep(1)
    if h==0 and m==0 and s==0:
        print("the end")
        break 
    if s==0:
        m-=1
        s=60
    if m==0:
        h-=1
        m=60