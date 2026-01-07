t=int(input())

for _ in range(t):
    n=int(input())

    a=list(map(int,input().split()))
    x=a[0]-sum(a)
    max_x=x

    for i in range(1,n):
        x+=a[i]
        if i==1:
            x+=a[0]
        else:
            x+=abs(a[i-1])

        if x>max_x:
            max_x=x

    print(max_x)