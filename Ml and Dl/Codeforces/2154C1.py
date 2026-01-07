from collections import Counter

def unique_prime_sieve(limit):
    sieve = [[] for _ in range(limit + 1)]
    for i in range(2, limit + 1):
        if not sieve[i]:
            for multiple in range(i, limit + 1, i):
                sieve[multiple].append(i)
    return sieve

MAX_VAL = 200005
factors_map = unique_prime_sieve(MAX_VAL)


t = int(input())
for _ in range(t):
        n = int(input())
        a = list(map(int, input().split()))
        b = list(map(int, input().split()))
        
        evens = sum(1 for x in a if x % 2 == 0)
        
        global_counts = Counter()
        for x in a:
            for f in factors_map[x]:
                global_counts[f] += 1
        
        if any(c >= 2 for c in global_counts.values()):
            print(0)
            continue
            
        if evens == 1:
            print(1)
            continue
            
        ans = 2
        for x in a:
            can_fix_in_one = False
            for f in factors_map[x + 1]:
                if global_counts[f] > 0:
                    can_fix_in_one = True
                    break
            
            if can_fix_in_one:
                ans = 1
                break
        
        print(ans)





            
            


