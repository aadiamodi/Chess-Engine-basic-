t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    arr=[]
    ans=[0]*n
    finalans="YES"
    for i in range(n):
        arr.append(int(s[i]))
        if s[i]=="1":
            ans[i]=1

    i=0
    while i+2<n:
        if arr[i]==0 and arr[i+1]==1 and arr[i+2]==0:
            ans[i+2]="l"
            ans[i]="r"
            i+=3
        else:
            i+=1
        if 0<=i-2<n:
            if ans[i-2]=="l" and ans[i-1]==1 and ans[i]==0:
                ans[i]="r"
                i+=1
        
            
    print(ans)


    
 
            



        

    print(finalans)










    
        


