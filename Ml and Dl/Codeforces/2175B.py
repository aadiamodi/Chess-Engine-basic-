t = int(input())
for _ in range(t):
        n,l,r=map(int,input().split())
        ans=[]
        for i in range(1,n+1):
            if i==r:
                p_curr=l-1
            else:
                p_curr=i
            
            if (i-1)==r:
                p_prev=l-1
            else:
                p_prev=i-1
                
            ans.append(p_curr^p_prev)
            
        print(*ans)
   
