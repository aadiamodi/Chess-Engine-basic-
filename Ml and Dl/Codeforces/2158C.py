t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))


    dp1 = [0] * n
    dp1[0] = a[0]
    for i in range(1, n):
        dp1[i] = max(dp1[i-1] + a[i], a[i])
    
  
    dp2 = [0] * n
    dp2[n-1] = a[n-1]
    for i in range(n-2, -1, -1):
        dp2[i] = max(dp2[i+1] + a[i], a[i])

    
    if k % 2 == 0:
        print(max(dp1))

    else:
        max_ans = -float('inf')
        for i in range(n):
            current_val = a[i] + b[i]
            
            # Add best positive prefix ending at i-1
            if i > 0:
                current_val += max(0, dp1[i-1])
            
            # Add best positive suffix starting at i+1
            if i < n - 1:
                current_val += max(0, dp2[i+1])
            
            max_ans = max(max_ans, current_val)
            
        print(max_ans)


        