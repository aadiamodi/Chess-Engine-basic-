t=int(input())
for _ in range(t):
    n=int(input())
    b=list(map(int,input().split()))
    a=[0]*n
    counter=0
    occurence={}
    checker=True
    for i in range(n):
        if b[i] not in occurence:
            occurence[b[i]]=1
        else:
            occurence[b[i]]+=1
    for k,v in occurence.items():
        counter+=v//k
        if v%k!=0:
            checker=False
            break

    value={}
    if checker:
        num=0
        prev=b[0]
        while num<=counter-1:
            for i in range(n):
                #num part
                if i==0:
                    a[i]=num
                    num+=1
                elif b[i]!=prev:
                    num+=1
                elif occurence[b[i]]%b[i]==0:
                    num+=1
                #occurence part
                if occurence[b[i]]!=0 and occurence[b[i]]%b[i]==0:
                    a[i]=num
                    occurence[b[i]]-=1
                    value[b[i]]=num
                elif occurence[b[i]]%b[i]!=0:
                    a[i]=value[b[i]]
                    occurence[b[i]]-=1
        print(*a)
    else:
        print(-1)
    
