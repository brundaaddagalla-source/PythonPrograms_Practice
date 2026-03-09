t=int(input())
for i in range(t):
    n=int(input())
    l=list(map(int,input().split()))
    bh=l[-1]
    c=0
    for j in range(len(l)-2,-1,-1):
        if l[j]<bh:
            break
        c=c+1
    print(c)
