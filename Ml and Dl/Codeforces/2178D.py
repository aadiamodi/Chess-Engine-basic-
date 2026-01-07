t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    a=list(map(int,input().split()))
    h=a.copy()
    #314 676 987 998 999 1000
    #0   676 600 0    999 2
    

    if 2*m>n:
        print(-1)
        continue
    a_with_index=[]
    for i in range(n):
        a_with_index.append((a[i],i))
    
    a_with_index.sort(key= lambda x:x[0])

    ops=[]
    if m>0:
        s=n-2*m
        for j in range(s):
            ops.append((a_with_index[j][1]+1,a_with_index[j+1][1]+1))
        for j in range(n-m,n):
            ops.append((a_with_index[j][1]+1,a_with_index[j-m][1]+1))
    else:
        cur=0
        for j in range(n-2,-1,-1):
            cur+=a_with_index[j][0]
            if cur>=a_with_index[-1][0]:
                break
        else:
            print(-1)
            continue
        for v in range(j):
            ops.append((a_with_index[v][1]+1,a_with_index[v+1][1]+1))
        for v in range(j,n-1):
            ops.append((a_with_index[v][1]+1,a_with_index[n-1][1]+1))

    print(len(ops))
    for op in ops:
        print(*op)

        
        
        

