mos=[2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,1,3,5,7,9,11,13,15,17,19,21,23,27,29,31,33,35,37,39,41,43,45,47,49,51,]
chet=[]
nechet=[]
for i in range(len(mos)):
    if mos[i] % 2 == 0:
        chet.append(mos[i])
    else:
        nechet.append(mos[i])    
print(chet,nechet)