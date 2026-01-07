def permutation(s):
    per=[]
    if len(s)<=1:
        return [s]
    n=len(s)
    for i in range(n):
        char=s[i]
        remaining_string=s[:i]+s[i+1:]
        perm=permutation(remaining_string)
        for sub_perm in perm:
            per.append(char+sub_perm)
    return per

t=int(input())
for _ in range(t):
    n,j,k=map(int,input().split())
    u=str(n)
    z=len(u)
    per=permutation(u)
    for i in range(len(per)):
        per[i]=int(per[i])
    per.sort()
    j_num=str(per[j-1])
    k_num=str(per[k-1])
    countA=0
    for i in range(z):
        if j_num[i]==k_num[i]:
            countA+=1
    countB=z-countA
    print(str(countA)+"A"+str(countB)+"B")