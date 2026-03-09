import itertools as it
n=int(input("Enter number of candies: "))
li=int(input("Enter maximum candies per child: "))
p=it.product(range(li+1),repeat=3)
c=0
for i in p:
    if sum(i)==n:
        c+=1
print("Number of ways to distribute",n,"candies with the limit of",li,":",c)
