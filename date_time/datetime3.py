import datetime as d
import pytz as pz
eu=d.datetime.now(pz.timezone('Europe/Oslo'))
us=d.datetime.now(pz.timezone('US/Central'))
zu=d.datetime.now(pz.timezone('Zulu'))
et=d.datetime.now(pz.timezone('Etc/GMT-6'))
au=d.datetime.now(pz.timezone('Australia/Perth'))
ak=d.datetime.now(pz.timezone('Asia/Kolkata'))
print('Present time in different timezones:')
print('Europe/Osla:',eu)
print('US/Central:',us)
print('Zulu:',zu)
print('Etc/GMT-6:',et)
print('Australia/Perth:',au)
print('Asia/Kolkata:',ak)

