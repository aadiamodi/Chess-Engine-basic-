"""
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    a=[0]+a

    #4 9 6 8 2 6 7 8 2 7
    gcd=1
    num1=[0]*(n+1)
    min_num=1000000
    for i in range(1,n+1):
        num1[a[i]]+=1
    


    #gcd=3
    #choose a gcd and then count the number of numbers which are not breakable ie till 3*i and find if any number greater than that which is not divisible by that number 
    #does not occur 2 or more times
    count=0
    index=0
    for i in range(1,n+1):
        count+=num1[i]
        if count>k:
            index=i
            break


    ans=1
    sum1=0
    for i in range(1,index+1):
        numbernotbreakable=0
        for j in range(i+1,n+1):
            if j%i!=0:
                if j<=4*i:
                    numbernotbreakable+=num1[j]
                else:
                    #it can be spilt regardless if it divisible or not 
                    break

        
        if k-sum1>=numbernotbreakable:
            ans=i
        sum1+=num1[i]

    print(ans)
"""

t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    
    cnt = [0] * (n + 1)
    for x in a:
        cnt[x] += 1
        
    pref = [0] * (n + 1)
    current = 0
    for i in range(1, n + 1):
        current += cnt[i]
        pref[i] = current
        
    ans = 1
    for d in range(n, 1, -1):
        limit = 4 * d - 1
        if limit > n:
            limit = n
            
        bad_count = pref[limit]
        bad_count -= cnt[d]
        
        if 2 * d <= n:
            bad_count -= cnt[2 * d]
            
        if 3 * d <= n:
            bad_count -= cnt[3 * d]
            
        if bad_count <= k:
            ans = d
            break
            
    print(ans)











    
    
    
    




    

