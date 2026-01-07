t=int(input())
for _ in range(t):
    l,r=map(int,input().split())
    L,R=map(int,input().split())
    s=max(l,L)
    e=min(r,R)
    if s>e:
        print(1)
    else:
        ans=e-s
        if min(l,L)<s:ans+=1
        if max(r,R)>e:ans+=1
        print(ans)