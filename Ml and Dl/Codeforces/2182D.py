from math import factorial

t=int(input())

mod=998244353





for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    box=a[1:]
    sum_a=sum(a)
    ans=-1

    #p=q*a+r
    #the sum/q will be the number of time loop went and r are the elements which will have to give extra
    q=sum_a//n 
    r=sum_a%n

    #if any element is greater than q+1 then they wont be zero at end and if the number of box with q+1 are greater than r then also ans=0
    count=0
    for i in range(n):
        if box[i]>(q+1):
            ans=0
            break
        elif box[i]==(q+1):
            count+=1
        if count>r:
            ans=0
    
    if ans!=0:
        
        #count ko r seat mein arrange*rest ko n-count mein arrange
        ans=int(factorial(r)*factorial(n-count)//factorial(r-count))%mod
        print(ans)



    else:
        print(ans)














