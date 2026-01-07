t=int(input())
for _ in range(t):
    k,x=map(int,input().split())
    #a00
    #0a0
    #0
    #x=4,k=5
    #abcd
    #dabc
    #cdab
    #bcda
    #eeee
    print(k*x+1)