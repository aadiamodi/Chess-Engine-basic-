
    #i have to check if a square is max_x ,max_y both or min_x,min_y or both
    #if the index of cell with max x and max y is same then max x and max y becomes the previous max x and max y
    #similarly if the index of max x and min y are same then the value of max x is prev max x and prev min y and same for min x and max y
    #edge case is if the entire area is filled like if every element is in one line then max x and min x cannot be prev max x and prev min x
    #to check is the edge case i will have to find the area with prev (max x -min x )*prev(max y -min y) and see how many spaces are remaining 
    #if there are more than 2 then i can do step 3

t=int(input())
for _ in range(t):
    n=int(input())
    monsters=[]
    xs=[]
    ys=[]
    for i in range(n):
        coords=list(map(int,input().split()))
        x,y=coords[0],coords[1]
        monsters.append((x,y))
        xs.append(x)
        ys.append(y)

    if n==1:
        print(1)
        continue


    xs.sort()
    ys.sort()


    width=xs[-1]-xs[0]+1
    height=ys[-1]-ys[0]+1
    ans=width*height

    for x,y in monsters:
        if x==xs[0] or x==xs[-1] or y==ys[0] or y==ys[-1]:
            if x==xs[0]:
                next_min_x=xs[1]
            else:
                next_min_x=xs[0]
            if x==xs[-1]:
                next_max_x=xs[-2]
            else:
                next_max_x=xs[-1]
            if y==ys[0]:
                next_min_y=ys[1]
            else:
                next_min_y=ys[0]
            if y==ys[-1]:
                next_max_y=ys[-2]
            else:
                next_max_y=ys[-1]

            w=next_max_x-next_min_x+1
            h=next_max_y-next_min_y+1
            area=w*h
            if area>n-1:
                if area<ans:
                    ans=area
            else:
                area2=area+min(w,h)
                if area2<ans:
                    ans=area2
    print(ans)


        


        