t=int(input())
for _ in range(t):
    n=int(input())
    p=list(map(int,input().split()))
    ans="Yes"
    prev_min=p[0]
    prev_max=p[-1]
    
    pref_min=[0]*n
    suff_max=[0]*n

    for i in range(n):
        prev_min=min(p[i],prev_min)
        pref_min[i]=prev_min

    for i in range(n-1,-1,-1):
        prev_max=max(prev_max,p[i])
        suff_max[i]=prev_max
    for i in range(n):
        if pref_min[i-1]>=suff_max[i]:
            ans="No"
            break

    print(ans)


