import math
num = 33
print("Square root of", num, "is", math.sqrt(num))

import random
print("Random number between 11 and 31:", random.randint(11, 31))

import statistics
data = [90, 110, 150, 190, 210]
print ("Mean of data is", statistics.mean(data))

import time
print("Waiting 5 seconds..")
time.sleep(5)
print("Done waiting!")

import os
print("Files in current directory:", os.listdir('.'))

from datetime import datetime 
now = datetime.now()
print("Current date and time:", now)

import random
items = [11, 22, 33, 44, 55]
random.shuffle(items)
print("Shuffled List:", items)

import math
angle = math.radians(85)
print("Sine of 85 degrees is", math.sin(angle))

import uuid
print("Generated UUID:", uuid.uuid4())

import calendar
print(calendar.month(2026,1))