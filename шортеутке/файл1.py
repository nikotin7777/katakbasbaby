with open("txt/tablichko.txt","r+") as info:
    a=info.read()
    if a=="anatoliy" or a=="grigoriy" or a=="aleksey":
        print("its men")
    elif a=="oleg" or a=="sveta":
        print("its girl")



