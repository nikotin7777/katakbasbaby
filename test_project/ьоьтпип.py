stroka = "12112431111"

maksimalnayaposledovatenlnos = []
tupayavremenayaposledovatelnost = [stroka[0]]

for i in range(1, len(stroka)):
    if stroka[i] == stroka[i-1]: 
        tupayavremenayaposledovatelnost.append(stroka[i])
    else: 
        if len(tupayavremenayaposledovatelnost) > len(maksimalnayaposledovatenlnos):
            maksimalnayaposledovatenlnos = tupayavremenayaposledovatelnost
       
        tupayavremenayaposledovatelnost = [stroka[i]]


if len(tupayavremenayaposledovatelnost) > len(maksimalnayaposledovatenlnos):
    maksimalnayaposledovatenlnos = tupayavremenayaposledovatelnost

print(f"Самая длинная последовательность: {''.join(maksimalnayaposledovatenlnos)}")
print(f"Длина: {len(maksimalnayaposledovatenlnos)} символов")