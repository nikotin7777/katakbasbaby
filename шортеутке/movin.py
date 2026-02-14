print("введите 4 числа")
C=int(input())
Y=int(input())
K=int(input())
A=int(input())
if C<=Y and C<=K and C<=A:
    print(f"{C} наименьшее из всех чисел")
if Y<=C and Y<=K and Y<=C:
    print(f"{Y} наименьшее из всех чисел")
if K<=C and K<=Y and K<=A:
    print(f"{K} наименьшее из всех чисел")
if A<=C and A<=K and A<=Y:
    print(f"{A} наименьшее из всех чисел")
