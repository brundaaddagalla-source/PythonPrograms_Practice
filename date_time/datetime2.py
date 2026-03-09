import datetime as d
p=d.datetime.now()
p1=p.strftime('%a %d-%m-%Y')
print('Today is',p1)
p2=p.strftime('%B %d, %Y %I:%M:%S %p')
print("This month is",p2)
p3=p.strftime('%d-%m-%y %I:%M:%S %p')
print("The date and time are",p3)

