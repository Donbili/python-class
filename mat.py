import math
import random

x = math.pi
print(x)

# nearest int upwards
y = math.ceil(2.5)
print(y)

# random int downwards
z = math.floor(2.5)
print(z)

a = min(10,50,70)
print(a)
b = max(10,50,70)

# multiple of he first number by the second
c = pow(5,4)
print(c)

#  gettina a squareroot
s = math.sqrt(64)
print(s)

# to get a random number especially in generating serial numbers
print(random.random())
r = random.randint(1, 10)
print(r)

# random element in list
colors = ['red', 'green', 'blue']
print(random.choice(colors))

items=[1, 2, 3, 4]
random.shuffle(items)
print(items)

f = random.uniform(5, 10)
print(f)

# arithmetics
i = 10
j = 3
print(i+j)
print(i-j)
print(i*j)
print(i/j)
# returns floor division
print(i//j)

# modulus reminder
print(i%j)
# print power
print(i**j)