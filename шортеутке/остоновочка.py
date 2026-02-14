
sum=0
enter=""
while enter !="stop":
    enter=input()
    if enter=="stop":
        print("остановочка")
        break 
    else:
        enter=int(enter)
        sum+=enter
print(sum)