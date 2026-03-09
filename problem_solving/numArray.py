class NumArray:
    def __init__(self,nums):
        self.nums=nums
    def update(self,i,v):
        self.nums[i]=v
        return self.nums
    def sumRange(self,l,r):
        return sum(self.nums[l:r+1])

num=list(map(int,input("Enter values of list: ").split()))
n=NumArray(num)
print("\n-----MENU-----")
print("1. Sum Range")
print("2. Update")
print("3. Exit")
while True:
    c=int(input("Enter choice: "))
    if c==1:
        l=int(input("Enter left limit: "))
        r=int(input("Ente right limit: "))
        x=n.sumRange(l,r)
        print("Sum of elements in the range",l,"to",r,":",x)
    elif c==2:
        i=int(input("Enter list index to be updated: "))
        v=int(input("Enter new value: "))
        x=n.update(i,v)
        print("List after updating: ",x)
    elif c==3:
        print("Exiting")
        break
    else:
        print("Please enter valid choice")
        
