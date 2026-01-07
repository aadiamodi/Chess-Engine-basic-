"""
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    if k%2==1:
        ans=[n]*(k)
        
    else:
        ans=[n]*(k-2)
        binary=int(bin(n)[2:])
        bi_str=str(binary)
        p=len(bi_str)

        str2=""
        possible=False
        for i in range(1,p):
            if bi_str[i]=="0" and bi_str[i-1]=="1":
                if i==1:
                    continue
                else:
 
                    str2=bi_str[:i-1]
                    index=i
                    possible=True
                    break
        if possible:
            
            str2=str2+"0"+"1"*(p-index)
    
            num1=int(str2,2)
            binary
            num2=n^num1
            ans.append(num1)
            ans.append(num2)
    
        else:
            ans.append(n)
            ans.append(0)

    print(*ans)
"""


t_str = input().strip()
if t_str:
    t = int(t_str)
    for _ in range(t):
        line = input().split()
        if not line:
            continue
        
        n = int(line[0])
        k = int(line[1])

        if k % 2 == 1:
            ans = [n] * k
        else:
            ans = [n] * (k - 2)
            
            best_a = n
            best_b = 0
            max_sum = n
            
            msb = n.bit_length() - 1
            
            for i in range(msb):
                if (n >> i) & 1:
                    cand_a = (n ^ (1 << i)) | ((1 << i) - 1)
                    cand_b = n ^ cand_a
                    
                    if cand_a + cand_b > max_sum:
                        max_sum = cand_a + cand_b
                        best_a = cand_a
                        best_b = cand_b
            
            ans.append(best_a)
            ans.append(best_b)

        print(*(ans))