print("Напишите слово")

answer=input()

chetchik=len(answer)

if chetchik<=5:
    print("это короткое слово")
elif chetchik<=10:
    print("это среднее слово")
elif chetchik>10:
    print("это длинное слово")

