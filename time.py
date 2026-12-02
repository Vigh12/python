import time
timestamp=time.strftime('%H:%M:%S')
print(timestamp)
hour=int(time.strftime('%H'))
print(hour)
minutes=int(time.strftime('%M'))
print(minutes)
seconds=int(time.strftime('%S'))
print(seconds)

if(4>hour>11  ):
    print("Good Morning sir")
elif(12>=hour>=3 ):
    print("Good afternoon Sir")
else:
    print("Good Evening sir")

