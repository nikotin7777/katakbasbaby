import os
info=open("txt/tablichko.txt","r")
stroka=[]
try:
    simvol=info.read()
    for i in simvol:
        if i.isdigit( ):
            i=str(i)
            stroka.append(i)
    print(stroka)
finally:
    info.close()
info1=open("txt/tablichko.txt","w")
try:
    a=info.read
    info1.write("ETO KAKBY VIRUS")
    
   

    



finally:
    info1.close()
    info.close()
os.rename("txt/tablichko.txt","txt/tablichka.bat")