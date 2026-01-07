t=int(input())
for _ in range(t):
    n=int(input())
    a=[0]+list(map(int,input().split()))
    b=[0]+list(map(int,input().split()))

    awitha=[]
    bwithb=[]
    awithb=[]

    #4 3 2 1 
    op=0
    for i in range(1,n+1):
        exchanged=False
        for j in range(1,n-i+1):
            if a[j+1]<a[j]:
                awitha.append((1,j))
                a[j],a[j+1]=a[j+1],a[j]
                op+=1
                exchanged=True
        if exchanged==False:
            break
    op2=0
    for i in range(1,n+1):
        exchanged=False
        for j in range(1,n-i+1):
            if b[j+1]<b[j]:
                bwithb.append((2,j))
                b[j],b[j+1]=b[j+1],b[j]

                op2+=1
                exchanged=True
        if exchanged==False:
            break
    
    op3=0
    for i in range(1,n+1):
        if b[i]<=a[i]:
            awithb.append((3,i))
            op3+=1
            a[i],b[i]=b[i],a[i]
    print(op+op2+op3)
    for i in awitha:
        print(*i)
    for i in bwithb:
        print(*i)
    for i in awithb:
        print(*i)







