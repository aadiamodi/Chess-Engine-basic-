from collections import Counter


test = int(input())
for _ in range(test):

    s=input().strip()
    t=input().strip()
    
    t_counts=Counter(t)
    is_possible=True
    

    for char_s in s:
        if t_counts[char_s]>0:
            t_counts[char_s]-=1
        else:
            is_possible = False
            break
    
    if is_possible:
       
        remaining_t_chars = []
        for char, count in sorted(t_counts.items()):
            if count>0:
                remaining_t_chars.extend([char]*count)
        

        result=[]
        p_r=0
        p_s=0
        
        while p_r<len(remaining_t_chars) or p_s<len(s):
            
            if p_s==len(s):
                result.extend(remaining_t_chars[p_r:])
                break
            
            if p_r == len(remaining_t_chars):
                result.append(s[p_s])
                p_s+=1
                continue
                
            char_r = remaining_t_chars[p_r]
            char_s=s[p_s]
            
            
            if char_r < char_s:
                result.append(char_r)
                p_r+=1
            else:
                result.append(char_s)
                p_s+=1
        
        print("".join(result))
    else:
        print("Impossible")


