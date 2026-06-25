# Random Module--

import random
print(random.randint(1,8))

# Random Choice--

import random
fruits = ["Apple","Banana","Grapes", "Oranges","Papaya"]
print(random.choice(fruits))


# Random Shuffle--

import random
cards = [1,2,3,4,5]
random.shuffle(cards)
print(cards)

# Time Module--

import time

print("Hello")
time.sleep(5)
print("World")

# DateTime Module--

from datetime import datetime
now = datetime.now()
print(now)

# Calender Module--

import calendar
print(calendar.month(2026,6))
print(calendar.month(2025,7))
