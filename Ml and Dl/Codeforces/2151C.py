t = int(input())
for _ in range(t):
    n = int(input())
    v = list(map(int, input().split()))

    ans = [0] * (n + 3)
    for i in range(0, 2 * n, 2):
        ans[1] -= v[i]
    for i in range(1, 2 * n, 2):
        ans[1] += v[i]
        ans[2] -= v[i]
    for i in range(2, 2 * n, 2):
        ans[2] += v[i]
    ans[2] += 2 * v[-1] - v[0]

    for i in range(3, n + 1):
        ans[i] = ans[i - 2] + 2 * (v[-i + 1] - v[i - 2])


    print(*ans[1:n+1])











             



        




                



