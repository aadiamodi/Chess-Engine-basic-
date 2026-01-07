import bisect
from sortedcontainers import SortedList


t = int(input())
for _ in range(t):
    n,m=map(int, input().split())
    z =list(map(int, input().split()))  # my swords
    b =list(map(int, input().split()))  # monster hp
    c =list(map(int, input().split()))  # the new sword i get

    a=SortedList(z)
    

    monster_with_zero = []
    monster_with_nonzero = []

    for k in range(m):
        if c[k] == 0:
            monster_with_zero.append(b[k])
        else:
            monster_with_nonzero.append((b[k], c[k]))
            
    # Sort both lists by monster HP (weakest to strongest)
    monster_with_nonzero.sort() 
    monster_with_zero.sort()
    slayn = 0
    for monster_hp, drop_val in monster_with_nonzero:

        idx = bisect.bisect_left(a, monster_hp)
        
        if idx < len(a):
            current_sword = a.pop(idx)
            
            new_sword = max(current_sword, drop_val)
            a.add(new_sword)
            
            slayn += 1
            
    # 2. Consumption Phase: Kill monsters that give nothing (c=0)
    for monster_hp in monster_with_zero:
        # Find weakest sword >= monster_hp
        idx = bisect.bisect_left(a, monster_hp)
        
        if idx < len(a):
            # Sword is consumed permanently
            a.pop(idx)
            slayn += 1
        else:
            
            break

    print(slayn)



    




