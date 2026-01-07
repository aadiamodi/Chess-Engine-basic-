
"""
from collections import Counter
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))

    frq=Counter(a)

    l=list(frq.items())
    l.sort(key=lambda x:x[0],reverse=True)
    #if no of sides are even then they can easily come
    #however i can always use 1 side which is odd 
    #what i can do it go through the list and if even remove commpletely and also count them
    #as i would need at least one even pair
    #i also need to remove the even part of odd number or if it is 3 then get 2
    n=len(l)
    p=0
    even_count=0
    remaining=[]
    for i in range(n):
        if l[i][1]%2==0:
            p+=l[i][1]*l[i][0]
            even_count+=l[i][1]
        else:
            p+=(l[i][1]-1)*l[i][0]
            even_count+=l[i][1]-1
            remaining.append([l[i][0],1])

    #taking the first,second and  largest odd sides or but i cannot have 
    #i have to select the largest 2 such that the sum of first and p is larger than the second
     
    odd_count=0
    k=len(remaining)
    index=0
    if k>1:
        found=False
        while index+1<k:
            first=remaining[index][0]
            second=remaining[index+1][0]
            if second+p>first:
                p+=second+first
                odd_count=2
                found=True
                break
            else:
                index+=1
        if not found:
            if remaining[-1][0]<p:
                odd_count+=1
                p+=remaining[-1][0]
    elif k==1:
        if remaining[-1][0]<p:
                odd_count+=1
                p+=remaining[-1][0]
        
    
            
    side=odd_count+even_count
    if even_count>0 and side>2:
        print(p)
    else:
        print(0)

"""
from collections import Counter

t = int(input())
for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    frq = Counter(a)
    keys = sorted(frq.keys(), reverse=True)

    p_sum = 0
    pair_count = 0
    leftovers = []

    for k in keys:
        count = frq[k]
        if count >= 2:
            # Take all possible pairs
            use = (count // 2) * 2
            p_sum += use * k
            pair_count += use
            
        # If there's 1 left over (or it was an odd number like 3 or 5)
        if count % 2 == 1:
            leftovers.append(k)

    ans = 0
    
    # Option 1: Use only the pairs gathered (must be at least 3 sides)
    # Since they are pairs, the largest side 'L' will always be < (sum - L)
    # because there's at least one other side of the same length 'L'.
    if pair_count >= 3:
        ans = max(ans, p_sum)

    # Option 2: Try adding ONE leftover odd stick
    # The condition: the stick 's' must be < p_sum
    if pair_count >= 2: # Need at least 2 sticks (a pair) to add a 3rd
        for s in leftovers:
            if s < p_sum:
                ans = max(ans, p_sum + s)
                break # First one found is the largest possible

    # Option 3: Try adding TWO leftover odd sticks (s1 and s2)
    # The condition: largest stick s1 < p_sum + s2
    if len(leftovers) >= 2 and pair_count >= 2:
        for i in range(len(leftovers) - 1):
            s1 = leftovers[i]
            s2 = leftovers[i+1]
            if s1 < p_sum + s2:
                ans = max(ans, p_sum + s1 + s2)
                break

    print(ans)