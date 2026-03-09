import random
import datetime
print("Random number between 0 and 6: ",random.randrange(0,6))
print("Random number between 5 and 10: ",random.randrange(5,10))
print("Random number between 0 and 10, step 3: ", random.randrange(0,10,3))
sd=datetime.date(2022,2,10)
ed=datetime.date(2023,6,17)
t=(ed-sd).days
rn=random.randrange(t)
rd=sd+datetime.timedelta(days=rn)
print("Random date between",sd,"and",ed,":",rd)
