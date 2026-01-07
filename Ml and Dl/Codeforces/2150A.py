t=int(input())
for _ in range(t):
    n,m=map(int,input().split())
    instruction=input()
    a=list(map(int,input().split()))
    
    set_of_blacks=set(a)
    #BAB
    #1 2 3 4 5 6
    #w b b w b b
    

    
    for i in range(n):
        square=1
        index_instruction=0
        while index_instruction<=i:
            if instruction[index_instruction]=="A":
                square+=1
            else:
                square+=1
                while square  in set_of_blacks:
                    square+=1
            index_instruction+=1
        if square not in set_of_blacks:
            set_of_blacks.add(square)
    
    ls=list(set_of_blacks)
    ls.sort()
    print(len(ls))
    print(*ls)

    

    


        

    


            
                


