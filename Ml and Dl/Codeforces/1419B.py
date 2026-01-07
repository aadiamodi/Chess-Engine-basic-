t=int(input())
ans=[1]
exp=1

while ans[-1]<10**18+1:
    val=ans[-1]*2+4**exp
    ans.append(val)
    exp+=1
sum1=0
sumlist=[0]
i=0
while sum1<=10**18:
    sum1+=ans[i]
    i+=1
    sumlist.append(sum1)

for _ in range(t):
    x=int(input())
    
    for i in range(1,len(sumlist)):
        if sumlist[i]==x:
            finalans=i
            break
        elif sumlist[i]>x:
            finalans=i-1
            break
    print(finalans)


    
    
        









