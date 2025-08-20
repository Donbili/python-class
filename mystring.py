# numbers
x = 5
y = 5.2
z = 5j
print(type(x))
print(type(y))
print(type(z))
# type conversion
# convert from int to float
x1 = float(x)
print(x1)
# convert from float to int
y1 = int(y)
print(y1)
# convert from int to complex
x2 = complex(x)
print(x2)
a = 5
print(type(a))
a1 = str(a)
print(type(a1))

# strings
text = "hello world"
text2 = 'hello world'

# multipple strings
""""my name id nnnn fffffff tttttt jjjjju gggggg fffffff ddddd"""

txt = "Hello, World"
print (len(txt))
print(txt[0:5])
print(txt[:5])
print(txt[7:])
print(txt[7:12])
print(txt[-6:-2])

print(txt.upper())
print(txt.lower())

print(txt.capitalize())

tx = " Hello World "
print(len(tx))
tx2 = tx.strip()
print(len(tx2))
r = tx.replace('World', 'Class')
print(r)

fname = 'james'
lname = 'Peter'
age = 20
print(fname + " " + lname) 
print("My name is" + fname)
print(fname, lname)
print('My name is', fname)
print(f"{fname} {age}")
print(f'{fname} {age}')
print(f'{fname} is {age} years old')
print(fname, age)
print('my name is', fname, 'and i am', age,'years old')




 