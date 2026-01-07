t=int(input())
for _ in range(t):
    n,k,q=map(int,input().split())
    tuplewith1=[]
    tuplewith2=[]
    ans=[0]*(n+1)
    track1=[0]*(n+1)
    track2=[0]*(n+1)
    for i in range(q):
        c,l,r=map(int,input().split())
        #keepng track of each condition if it satistfies condition of 1 or 2 or both
        if c==1:
            tuplewith1.append((c,l,r))
            for i in range(l,r+1):
                track1[i]=1

        if c==2:
            tuplewith2.append((c,l,r))
            for i in range(l,r+1):
                track2[i]=1


    num1=0
    for i in range(1,n+1):
        if track1[i]==1 and track2[i]==1:
            ans[i]=k+1
        elif track1[i]==1 and track2[i]==0:
            ans[i]=k
        elif track1[i]==0 and track2[i]==1:
            ans[i]=i%k
    ans.pop(0)
    print(*ans)



    
