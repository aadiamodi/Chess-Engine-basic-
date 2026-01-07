import math

t = int(input())
for _ in range(t):
    n,k=map(int,input().split())
    d = 9+8*(n+k)
    a = (math.isqrt(d)-3)//2
    print(n-a)