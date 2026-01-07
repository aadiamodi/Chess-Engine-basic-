t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    set1=set(a)
    d=len(set1)
    x=d
    while x not in set1:
        x+=1
    print(x)
