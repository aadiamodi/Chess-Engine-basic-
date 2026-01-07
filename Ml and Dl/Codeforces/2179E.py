
t = int(input())
for _ in range(t):
        n, x, y = map(int, input().split())
        s = input().strip()
        p = list(map(int, input().split()))
        
        sum_p = sum(p)
        if x + y < sum_p:
            print("NO")
            continue
        
        req_x = 0
        req_y = 0
        has_0 = False
        has_1 = False
        
        for i in range(n):
            min_to_win = (p[i] // 2) + 1
            if s[i] == '0':
                req_x += min_to_win
                has_0 = True
            else:
                req_y += min_to_win
                has_1 = True
        
        if x < req_x or y < req_y:
            print("NO")
        elif not has_1:
            if x >= y + n:
                print("YES")
            else:
                print("NO")
        elif not has_0:
            if y >= x + n:
                print("YES")
            else:
                print("NO")
        else:
            print("YES")