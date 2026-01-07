t=int(input())
for _ in range(t):
    n=int(input())
    s=input().strip()
    
    has_2026="2026" in s
    no_2025="2025" not in s
    
    if has_2026 or no_2025:
        print(0)
    else:
        print(1)