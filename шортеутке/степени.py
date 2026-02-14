N=input()
S=input()
N=int(N)
S=int(S)
S=S-1
A=N
for i in range (S):
    print(N)
    N=N*A
print(N)
