"""
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    q=list(map(int,input().split()))
    a=[]
    for i in range(n):
        if q[i] not in a:
            a.append(q[i])

    a.sort()
    set1=set(a)
    list1=[]
    multiple=1
    while multiple<=k:
        multiplier=1
        possible=True
        while True:
            z=multiple*multiplier
            if z>k:
                break
            if z not in set1:
                possible=False
                break
            multiplier+=1
        if possible:
            list1.append(multiple)
        multiple+=1


    #then check if multiple of each number exist
    x=len(list1)
    for i in range(x):
        val1=list1[i]
        if val1!=-1:
            for j in range(i+1,x):
                val2=list1[j]
                if val2%val1==0:
                    list1[j]=-1
    #ans_list
    ans_list=[]
    for v in list1:
        if v!=-1:
            ans_list.append(v)

    #forming the list again to check if our ans is correct
    check_list=[]
    for v in ans_list:
        multiplier=1
        while multiplier*v<=k:
            check_list.append(multiplier*v)
            multiplier+=1
    check_set=set()
    list2=[]
    for i in check_list:
        if i not in check_set:
            check_set.add(i)
            list2.append(i)
    list2.sort()

    if list2==a:
        print(len(ans_list))
        print(*ans_list)
    else:
        print(-1)
"""
import sys

# Read all input data into a list of strings
input_data=sys.stdin.read().split()
if not input_data:sys.exit(0)

iterator=iter(input_data)
T=int(next(iterator))

# We no longer need to find K_max or pre-allocate memory.

for _ in range(T):
    N=int(next(iterator))
    K=int(next(iterator))
    A=[int(next(iterator)) for _ in range(N)]

    set_A=set(A)
    covered_set=set() 
    ans=[]

    # O(K log K) Sieve Logic
    for i in range(1,K+1):
        # Check against the memory-efficient set
        if i in covered_set:continue
        valid=True
        
        # Check validity and mark multiples (O(K/i) operations)
        for j in range(i,K+1,i):
            if j not in set_A:
                valid=False
                break
        
        if valid:
            ans.append(i)
            # Add all multiples to the set for future exclusion
            for j in range(i,K+1,i):covered_set.add(j)

    # Final Verification
    check=set()
    for x in ans:
        for j in range(x,K+1,x):check.add(j)

    if check==set_A:
        print(len(ans))
        print(*ans)
    else:print(-1)