t=int(input())
for _ in range(t):
    string=input()
    r=list(string)
    n=len(r)

    opr=0
    if n>1 and r[0]=="u":
        r[0]="s"
        opr+=1
    
    if n>1 and r[-1]=="u":
        r[-1]="s"
        opr+=1
    
    for i in range(1,n-1):
        if r[i]=="u" and r[i-1]=="u":
            r[i]="s"
            opr+=1
    print(opr)

    