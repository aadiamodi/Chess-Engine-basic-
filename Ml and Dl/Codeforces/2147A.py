t=int(input())
for _ in range(t):
    x,y=map(int,input().split())
    ans=0
    if x<y:
        ans=2
    elif x>=y+2 and y>1:
        ans=3
    else:
        ans=-1
    print(ans)

    
    