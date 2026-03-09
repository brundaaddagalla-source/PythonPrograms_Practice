class UnderAgeError(Exception):
    def __str__(self):
        return "You are Underage"
while True:
    try:
        a=int(input("Enter age: "))
        if a<0:
            raise ValueError
        if a<18:
            raise UnderAgeError()
        print("Valid Age")
        break
    except ValueError:
        print("Input is not valid, try again")
    except UnderAgeError as u:
        print(u)
        break
        
