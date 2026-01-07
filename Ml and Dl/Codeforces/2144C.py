t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))

    #i need to find the elements that i need to swap to make 
    #the array non decreasing 
    #a=2 1 4 
    #b=1 3 2
    #so at any indice i can exchange the elements or let them remain the same
    #if i have done this already till ith index then the array a and b must be on decreasing till the i th index
    #and if any moment i find that i cant continue the same array meaning both are not non decreasing then i can break
    
    dparray=[[0,0]]*n
    #first index will hold the number of combinations if i had not swapped the digit
    #second will hold the number of combinations if i had swapped the digits
    dparray[0][0]=1
    dparray[0][1]=1
    for i in range(1,n):
        prev_a=a[i-1]
        prev_b=b[i-1]
        curr_a=a[i]
        curr_b=b[i]


    


    
    
    
    """
    FCK yeah
    Actually, you've naturally derived the algorithm yourself! 
    In computer science, this specific approach is called Linear Dynamic Programming (specifically, DP on a sequence with a fixed number of states).
    """

