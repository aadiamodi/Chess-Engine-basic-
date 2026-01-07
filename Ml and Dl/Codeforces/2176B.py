t=int(input())
for _ in range(t):
    n=int(input())
    a=input()
    prev_zero=0
    prev_one=0
    distance=0
    for i in range(n+1):
        if a[i%n]=="1":
            prev_one=i
        else:
            prev_zero=i
            distance=max(distance,prev_zero-prev_one)
    print(distance)