t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort(reverse=True)
    even_list=[]
    even_count=0
    odd_list=[]
    odd_count=0
    

    

    for i in range(n):
        if a[i]%2==0:
            even_list.append(a[i])
            even_count+=1
        else:
            odd_list.append(a[i])
            odd_count+=1

    #if no odd
    if odd_count==0:
        ans=[0]*n
        print(*ans)
    #if one odd
    elif odd_count==1:
        ans=[0]*n
        ans[0]=odd_list[0]
        sum1=odd_list[0]
        for i in range(even_count):
            val=even_list[i]
            ans[i+1]=val+sum1
            sum1=ans[i+1]
        print(*ans)

    #if odd>1
    elif odd_count>1 and even_count==0:
        ans=[0]*n
        for i in range(0,n,2):
            ans[i]=odd_list[0]

        print(*ans)
        

    elif odd_count>0 and even_count>0:
        subsequence=[]
        subsequence.append(odd_list[0])
        sum1=odd_list[0]
        odd_list[0]=0
        odd_count-=1
        

        for i in range(even_count):
            sum1+=even_list[i]
            subsequence.append(sum1)

        ans=subsequence

        p=subsequence[-1]
        q=subsequence[-2]

        while len(ans)<n-1:
            ans.append(q)
            ans.append(p)
        
        if len(ans)==n-1:
            ans.append(0)
            print(*ans)
        else:
            print(*ans)


    #I have to find a continuous series
    #like if this is given 4 2 3 1 3 then to find s
    #5 5 3 3
    #6 4 4 2

    #5 5 3 3

    #5 11 15 19 21 0 0 0 
    #3 0 5 11 15 19 21 0

    #6 4 4
    #5 5  
    #0 3 0 5 11 15 19


    #6 4 4 4
    #5 3 3 1

    #2
    #5 3 

    #5 7 0 0 0
    #1 0 





    #even[0]+odd
