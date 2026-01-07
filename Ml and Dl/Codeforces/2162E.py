t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    seta=set(a)
    missing=[]
    for i in range(1,n+1):
        if i not in seta:
            missing.append(i)
    ans=[]
    while missing:
        ans.append(missing[-1])
        missing.pop()
    if len(ans)>=k:
        print(*ans[:k])
    else:
        l=len(ans)
        if l>=1:
            remaining=k-l
            remaining_ans=[0]*remaining
            #5 5
            #1 2 3 3 1 
            #so i have to check about all the element in ans
            #for the next element will depend upon the previous elements

            
            print(*ans)
        else:
            remaining=k
            for i in range(remaining):
                ans.append(a[i])
            print(*ans)
        
