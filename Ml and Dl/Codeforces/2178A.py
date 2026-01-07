t=int(input())
for _ in range(t):
    s=input()
    count=s.count("Y")
    if count>1:
        print("NO")
    else:
        print("YES")