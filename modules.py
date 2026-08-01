#part A- Math Module
import math
print(math.sqrt(144))
print(math.pow(7,4))
print(math.pi)
radius=10
print(math.pi*10**2)

#part B -Random module
import random
dice=("here we print random no:", random.randint(50, 100))
print(dice)
#generate a 6 digit otp
otp=("generate otp", random.randint(100000,999999))
print(otp)
#random fruit
fruits= ["watermelon", "banana", "grapes", "orange", "mango"]
print("random fruit: ", random.choice(fruits))

#part c- Date and Time
import datetime
import time

#current date and time
now= datetime.datetime.now()
print("Current Date and time:", now)

#today's date 
today= datetime.date.today()
print("Today's Date:", today)

#3 sec wait
print("program started")
time.sleep(3)
print("program finished")
