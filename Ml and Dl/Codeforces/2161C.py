t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))

    a.sort()

    l=0
    r=n-1
    sum1=0
    sum_ans=0
    ans=[]
    while l<=r:
        if sum1+a[r]>=x:
            ans.append(a[r])
            sum1+=a[r]
            sum1=sum1%x
            sum_ans+=a[r]
            r-=1
        else:
            ans.append(a[l])
            sum1+=a[l]
            l+=1
    print(sum_ans)
    print(*ans)

        
        
        




