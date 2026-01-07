"""
t=int(input())
for _ in range(t):
    n=int(input())
    q=list(map(int,input().split()))
    a=[0]+q

    sum1=sum(a)
    # i have to use kadane algo to find which process of moving forward will cause the max change in my ans and doing little bit of maths
    maxval=sum1
    l1=0
    r1=0
    for l in range(1,n+1):
        for r in range(l,n+1):
            maxval=max(maxval,sum(a[:l])+sum(a[r+1:])+(r+l)*(r-l+1))
            l1=l
            r1=r
    
    print(maxval)

"""
        
t=int(input())
for _ in range(t):
    n=int(input())
    q=list(map(int,input().split()))
    a=[0]+q
    sum1=sum(a)

    b=[0]*(n+1)
    for i in range(1,n+1):
        b[i]=2*i-a[i]

    maxsubarraysum=0
    currentmax=0

    for i in range(1,n+1):
        currentmax+=b[i]
        #Reset if negative (start a new subarray)
        if currentmax<0:
            currentmax=0
        
        maxsubarraysum=max(maxsubarraysum,currentmax)

        
    ans=sum1+maxsubarraysum
    print(ans)
        
            




            

