import math
t=int(input())
for _ in range(t):
        n=int(input())
        a=list(map(int,input().split()))
        
        total_sum=0
        for i in range(n-1):
            total_sum+=abs(a[i]-a[i+1])
            
        max_reduction=abs(a[0]-a[1])
        
        last_red=abs(a[n-2]-a[n-1])
        if last_red>max_reduction:
            max_reduction=last_red
            
        for i in range(1,n-1):
            reduction=(abs(a[i-1]-a[i])+abs(a[i]-a[i+1]))-abs(a[i-1]-a[i+1])
            if reduction>max_reduction:
                max_reduction=reduction
        
        print(total_sum-max_reduction)
    


    
