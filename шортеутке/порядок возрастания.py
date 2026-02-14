A=input()
B=input()
C=input()
A=int(A)
B=int(B)
C=int(C)
if A<B<C:
    print(A,B,C)
elif A<C<B:
    print(A,C,B)
elif B<A<C:
    print(B,A,C)
elif B<C<A:
    print(B,C,A)
elif C<B<A:
    print(C,B,A)   
elif C<A<B:
    print(C,A,B)
elif A==C==B:
    print(A,C,B)