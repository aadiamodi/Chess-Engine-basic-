t=int(input())
for _ in range(t):
    n,m,k=map(int,input().split())
    experts=set(map(int,input().split()))
    
    individual_scores=[0]*(k+1)
    combo_bonuses={}
    guaranteed_points=0
    
    for _ in range(m):
        u,v=map(int,input().split())
        
        if u in experts and v in experts:
            guaranteed_points+=1
        elif u in experts and v not in experts:
            individual_scores[v]+=1
        elif u not in experts and v in experts:
            individual_scores[u]+=1
        else:
            if u==v:
                individual_scores[u]+=1
            else:
                if u<v:
                    mn,mx=(u,v) 
                else:
                    mn,mx=(v,u)
                pair=(mn,mx)
                if pair in combo_bonuses:
                    combo_bonuses[pair]+=1
                else:
                    combo_bonuses[pair]=1
    
    
    sorted_scores=sorted(individual_scores,reverse=True)
    max_gain=sorted_scores[0]+sorted_scores[1]
    
    for (u,v),bonus in combo_bonuses.items():
        total=individual_scores[u]+individual_scores[v]+bonus
        if total>max_gain:
            max_gain=total
            
    print(guaranteed_points+max_gain)