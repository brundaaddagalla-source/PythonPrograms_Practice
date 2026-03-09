class InvalidQuantityError(Exception):
    def __str__(self):
        return "The quantity of entered item should be positive!"

d={'milk':40,'eggs':5,'coffee':60,'bread':20,'rice':80}
tb=ta=0
c=0
print("-----ITEMS-----")
for i in d:
    print(i)
try:
    while True:
        item=input("Enter item (or) 'done' if shopping is done: ")
        if item.lower()=='done':
            break
        p=d[item.lower()]
        q=int(input(f"Enter quantity of {item}: "))
        c+=q
        if q<=0:
            raise InvalidQuantityError()
        tb=tb+(p*q)
        ta=ta+(p*q)+(p*q*0.18)
except KeyError:
    print("Sorry, item not available!")
except InvalidQuantityError as e:
    print(e)
finally:
    print("\n-----SHOPPING SUMMARRY-----")
    print("Total number of items purchased:",c)
    print("Price before GST:",tb)
    print("Price after GST:",ta)
    print("TOTAL BILL:",ta)



