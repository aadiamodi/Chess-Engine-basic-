t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    cost=0
    k=-max(a)

    for i in range(n):
        val=a[i]
        next_val=a[(i+1)%n]
        k+=max(val,next_val)
    print(k)

                
                
                
            
            