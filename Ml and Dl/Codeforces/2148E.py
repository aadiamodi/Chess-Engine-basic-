"""
from collections import Counter as cnt
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    l=0
    coun1=cnt(a)
    if any(v%k!=0 for v in coun1.values()):
        print(0)
        continue
    ans=0
    max1={x:coun1[x]//k for x in coun1}
    frq={}
    ans=0
    l=0
    for r in range(n):
        if a[r] in frq:
            frq[a[r]]+=1
        else:
            frq[a[r]]=1

        while True:
            exceed=False
            for x in frq:
                if frq[x]>max1[x]:
                    exceed=True
                    break
            if not exceed:
                break
            frq[a[l]]-=1
            if frq[a[l]]==0:
                del frq[a[l]]
            l+=1
        
        ans+=(r-l+1)
    print(ans)
""" 
import sys
input = sys.stdin.readline

def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    cnt = [0] * (n + 1)
    ct = [0] * (n + 1)
    
    for x in a:
        cnt[x] += 1
    
    for i in range(n + 1):
        if cnt[i] % k != 0:
            print(0)
            return
        cnt[i] //= k  # divide by k
    
    res = 0
    l = 0
    for r in range(n):
        ct[a[r]] += 1
        while ct[a[r]] > cnt[a[r]]:
            ct[a[l]] -= 1
            l += 1
        res += (r - l + 1)
    
    print(res)

# Main
tc = int(input())
for _ in range(tc):
    solve()





    