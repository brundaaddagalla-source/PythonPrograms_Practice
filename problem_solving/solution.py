import random

class Solution:
    def __init__(self,nums):
        self.ori=nums[:]
        self.nums=nums[:]
    def reset(self):
        self.nums=self.ori[:]
        return self.nums
    def shuffled(self):
        random.shuffle(self.nums)
        return self.nums
l=list(map(int,input("Enter list values: ").split()))
s=Solution(l)
print("\n-----MENU-----")
print("1. Shuffle")
print("2. Reset")
print("3. Exit")
while True:
    c=int(input("Enter choice: "))
    if c==1:
        print("Shuffled list: ",s.shuffled())
    elif c==2:
        print("List after resetting: ",s.reset())
    elif c==3:
        print("Exiting")
        break
    else:
        print("Please enter valid choice")
