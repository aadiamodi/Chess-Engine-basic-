t=int(input())
for _ in range(t):
    a,b=map(int,input().split())
    
    odd_sum=0
    even_sum=0
    h=1
    layer_size=1
    ans=0
    
    while True:
        if h%2!=0:
            odd_sum+=layer_size
        else:
            even_sum+=layer_size
            
        case1=(odd_sum<=a and even_sum<=b)
        case2=(odd_sum<=b and even_sum<=a)
        
        if case1 or case2:
            ans=h
            h+=1
            layer_size*=2
        else:
            break
            
    print(ans)