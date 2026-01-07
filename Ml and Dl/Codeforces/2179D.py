t=int(input())
for _ in range(t):
    n=int(input())
    odds=[]
    for k in range(n,0,-1):
        start=(1<<k)-1
        step=1<<(k+1)
        limit=1<<n
        
        for x in range(start, limit, step):
            odds.append(x)
            
    evens=[]
    for x in range(0,1<<n,2):
        evens.append(x)

    result=odds+evens
    print(*(result))