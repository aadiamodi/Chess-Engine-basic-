n,m,k=map(int,input().split())
#info of product type of say at node i(1) will be at index i-1(0)
nodeproducts=list(map(int,input().split()))
source=nodeproducts[0]
paths=[]
distance=[0 for i in range(k)]
for _ in range(m):
    intial,final=map(int,input().split())
    paths.append([intial,final])
for type in range(1,k+1):
    


