a=sorted(list(set(map(int,input().split()))))
n=int(input())
f=list(map(int,input().split()))
candidates=[]
for i in range(n):
    for val_a in a:
        candidates.append((f[i]-val_a,i))

        
candidates.sort()
ans=10**10
counts=[0]*n
unique_count=0
left=0
for right in range(len(candidates)):
    val_r,idx_r=candidates[right]
    if counts[idx_r]==0:
        unique_count+=1
    counts[idx_r]+=1
    while unique_count==n:
        diff=val_r-candidates[left][0]
        if diff<ans:
            ans=diff
        idx_l=candidates[left][1]
        counts[idx_l]-=1
        if counts[idx_l]==0:
            unique_count-=1
        left+=1
print(ans)



        