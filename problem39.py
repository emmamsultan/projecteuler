def cp(p):
    ans=0
    for a in range(1,p):
        for b in range(a,p):
            c=p-a-b
            if c>0 and a*a+b*b==c*c:
                ans+=1
    return ans            
for p in range(10,1000):
    c=cp(p)
    if c>6:
        print(p,c)
