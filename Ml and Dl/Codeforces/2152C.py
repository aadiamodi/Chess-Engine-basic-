"""
t=int(input())
for _ in range(t):
    n,q=map(int,input().split())
    a=list(map(int,input().split()))
    for m in range(q):
        x,y=map(int,input().split())
        l=a[x-1:y]
        cost=0
        e=l.count(0)
        f=l.count(1)
        if e%3!=0 or f%3!=0:
            print(-1)
        else:
            #checking for if pattern is continuous like-1010101...
            pattern=True
            
            for i in range(y-x):
                if l[i]==l[i+1]:
                    val=l[i]
                    pattern=False
                    break
            
            if not pattern:
                cost+=(e+f)//3
            else:
                cost+=(e+f)//3
                cost+=1
            print(cost)
"""

t=int(input())
for _ in range(t):
    n,q=map(int,input().split())
    a=list(map(int,input().split()))
    pref0=[0]*(n+1)
    pref1=[0]*(n+1)
    for i in range(n):
        pref0[i+1]=pref0[i]+(a[i]==0)
        pref1[i+1]=pref1[i]+(a[i]==1)
    same=[0]*n
    for i in range(n-1):
        same[i]=int(a[i]==a[i+1])
    prefsame=[0]*(n+1)
    for i in range(n-1):
        prefsame[i+1]=prefsame[i]+same[i]
    prefsame[n]=prefsame[n-1]
    for _ in range(q):
        x,y=map(int,input().split())
        e=pref0[y]-pref0[x-1]
        f=pref1[y]-pref1[x-1]
        if e%3!=0 or f%3!=0:
            print(-1)
            continue
        pattern=(prefsame[y-1]-prefsame[x-1]==0)
        cost=(e+f)//3
        if pattern:
            cost+=1
        print(cost)



            
