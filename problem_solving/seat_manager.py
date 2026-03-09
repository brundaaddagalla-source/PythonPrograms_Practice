class SeatManager:
    def __init__(self,n):
        self.seats=[i for i in range(1,n+1)]
    def reserve(self):
        self.seats.sort()
        s=self.seats.pop(0)
        print("Reserved seat number: ",s)
    def unreserve(self,r):
        self.seats.append(r)
        print("Seat number",r,"has been unreserved sucessfully")
print("-----SEAT MANAGER SYSTEM-----")
n=int(input("Enter number of available seats: "))
sm=SeatManager(n)
print("\nMenu:")
print("1. Reserve a seat")
print("2. Unreserve a seat")
print("3. Exit")
while True:
    c=int(input("\nChoice: "))
    if c==1:
        sm.reserve()
    elif c==2:
        r=int(input("Enter seat number to be unreserved: "))
        sm.unreserve(r)
    elif c==3:
        print("Thank you for using our services")
        break
    else:
        print("Please enter a valid choice")
