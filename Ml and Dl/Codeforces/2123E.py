from collections import Counter
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    f={}
    frq=[0]*(n+1)
    for i in range(n):
        frq[a[i]]+=1
        f[i]=0

    for i in range(n+1):
        f[a[i]]+=1
    

    
    
    #5 5 5 4 4 2 2 2 3 4 6 1 1 0 0
    #[2,2,3,1,3,3,1]
    #k=1
    #ans=3
    #k=2
    #ans=4
    #k=3
    #ans=6
    #k=8
    #
    