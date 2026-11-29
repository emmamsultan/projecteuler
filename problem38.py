def ispan(x):
    return "".join(sorted(str(x)))=='123456789'
def check(n):
    j=2
    temp=str(n)
    while len(temp)<9:
        temp+=str(n*j)
        j+=1
    if ispan(int(temp)):
        return(int(temp))
    return 0
for i in range(9,1000000):
    if check(i)>918273645:
        print(check(i))
