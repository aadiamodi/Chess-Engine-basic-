import math
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    found=False
    if n==1:
        if a[0]==1:
            found=True
            print(a[0]+k)
    if not found:
        for gcd in range(2,2*k+1):
            if math.gcd(gcd,k)>1:
                continue

            a_copy=a.copy()
            ans=True
            for i in range(n):
                if a_copy[i]%gcd==0:
                    continue
                for multiplier in range(k+1):
                    a_copy[i]=k*multiplier+a[i]
                    if a_copy[i]%gcd==0:
                        break
                if a_copy[i]%gcd!=0:
                    ans=False
            if ans:
                print(*a_copy)
                break


            
    
