class ParkingSystem:
    def __init__(self, big:int, medium:int, small:int):
        self.bs=big
        self.ms=medium
        self.ss=small
    def display_slots(self):
        print("\n-----AVAILABLE PARKING SLOTS-----")
        print("For big cars: ",self.bs)
        print("For medium cars: ",self.ms)
        print("For small cars: ",self.ss)
    def addCar(self, carType:int):
        if carType==1:
            if self.bs>0:
                self.bs-=1
                return True
        if carType==2:
            if self.ms>0:
                self.ms-=1
                return True
        if carType==3:
            if self.ss>0:
                self.ss-=1
                return True
        return False
b=int(input("Enter number of big parking slots: "))
m=int(input("Enter number of medium parking slots: "))
s=int(input("Enter number of small parking slots: "))
p=ParkingSystem(b,m,s)
p.display_slots()
print("\n-----PARKING CARS-----")
n=int(input("Enter number of cars to be parked: "))
for i in range(n):
    c=int(input("Enter type of car [1 for big, 2 for medium, 3 for small]: "))
    if c in [1,2,3]:
        x=p.addCar(c)
        if x:
            print("Car Parked Succesfully")
        else:
            print("Slot not available")
    else:
        print("Invalid car type")
print("After parking the cars,")
p.display_slots()
        

