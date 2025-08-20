# GOBAL VARIABLE
x = 5
def myFunction():
    print(x)
    # local variable
    y = 10
    print(y)
    # global z can be used to modify global.
    global z  
    z = 20
    
myFunction()
print(x)
print(z)


# lambda
add = lambda a, b: a + b
print(add(5, 3))

# same as:
def my_add(x, y):
    return x + y

ans = my_add(7, 8)
print("hi", ans)

# examples using one argument
num =lambda c: c + 10
print(num(2))

names = ['Rhoda', 'David',"jay"]
names.sort(key = lambda name: len(name))
print(names)