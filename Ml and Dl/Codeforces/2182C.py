t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    c=list(map(int,input().split()))
    


    valid_ab=0
    for i in range(n):
        possible=True
        for j in range(n):
            if a[j]>=b[(j+i)%n]:
                possible=False
                break
        if possible:
            valid_ab+=1
            
    valid_bc=0
    for i in range(n):
        possible=True
        for j in range(n):
            if b[j]>=c[(j+i)%n]:
                possible=False
                break
        if possible:
            valid_bc+=1
            

    
    print(n*valid_ab*valid_bc)









