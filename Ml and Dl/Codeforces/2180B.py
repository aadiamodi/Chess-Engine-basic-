t=int(input())
for i in range(t):
    n=int(input())
    a=list(input().split())
    string=a[0]
    for i in range(1,n):
        string=min(string+a[i],a[i]+string)
    print(string)

            