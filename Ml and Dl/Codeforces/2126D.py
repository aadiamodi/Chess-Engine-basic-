t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    casino=[]
    for i in range(n):
        l,r,real=map(int,input().split())
        casino.append((l,r,real))

    casino.sort(key=lambda x:x[0])

    
    coins=k
    found=True
    index=n

    for i in range(n):
            l,r,real=casino[i]
            if l>coins:
                  break
            if real>coins:
                  coins=real
    print(coins)

            



    



    
    
