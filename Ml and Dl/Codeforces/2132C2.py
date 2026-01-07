
t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    #i can but 3**x for 3**(x+1)+x*3**(x-1)
    #so i can find the least number of coins requaired but i will greatly exceed the number of maximum trades i can do
    #i have to check if i can do the trade in exactly k trade and try to maximize the number of trade as cost increase with x
    #12-110 min number i have to do is 2 trade and max trade i can do is 12
    #14-112 say i have k=5 then what can i do to max trade,i cant cause what i will be trying to do is any of the digit into 3 equal parts meaning i have to add atleast 2 trade
    #112 must have at least k=6 then i can do is 112-9+3+1*2 to 9+0+5 which would be 105 hence k=6,cost=15+15=30
    #or i could have done it 112 to 042 which would be 4(10)+6=46
    #say 34 -1021 k>=4 so say k=6 ,diff=2 so i have to break lowest first- hence use inverse string- 1201 to make 
    #0321 is better or 1014 then its 0321
    #(0,3),(1,10),(2,34),(3,108),(4,351)
    #so i have to iterate from 1021 then using the diff//2 which will give me the number of time i have to do the op
    #34 k=10 then -1021 ,diff=6 ,op=3 ,becomes 321 then 251 then 181 ,run a while until either op becomes 0 or the interger at index become zero

    v=n

    ternary_string="" 
    while v!=0:
        ternary_string=ternary_string+str(v%3)
        v=v//3
    p=len(ternary_string)
    l=[]
    min_op=0
    t_string=ternary_string[::-1]
    for i in range(p):
        if t_string[i]=="1":
            min_op+=1
        elif t_string[i]=="2":
            min_op+=2
        
        l.append(int(t_string[i]))

    if k<min_op:
        print(-1)
    else:
        if len(l)==1:
            cost=3*l[0]
            print(cost)
        else:
            if n==k:
                print(n*3)
            else:
                
                diff=k-min_op
                op=diff//2

                index=0
                
                while op>0 and index<p-1:
                    if l[index]==0:
                        index+=1
                    else:
                        if op>=l[index]:
                        

                            l[index+1]+=3*l[index]
                            
                            op-=l[index]
                            l[index]=0
                            index+=1
                        else:
                            l[index]-=op
                            l[index+1]+=3*op
                            op=0
                            
                cost=0
                l.reverse()
                for i in range(p):
                    if l[i]!=0:
                        x=i
                        if x==0:
                            cost+=3*l[i]
                        else:
                            cost+=(3**(x+1)+x*3**(x-1))*l[i]

                print(int(cost))
