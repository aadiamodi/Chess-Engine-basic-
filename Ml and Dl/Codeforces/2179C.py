t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()

    least_diff=a[1]-a[0]
    if least_diff>a[0]:
        ans=least_diff
    else:
        ans=a[0]
    print(ans)
    
    

    