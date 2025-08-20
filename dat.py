# join Lists
l1 = [2,5,6]
l2 = [300,500,900]
l3 = l1+ l2
print (l3)

l4 = [7,8,9]
l5 = [1,3,4]
l4.append(l5)
print(l4)
l4.extend(l5)
print(l4)

# copy Lists

l10 = l4.copy()
print(l10)

a3 =[4,10,4,9,4,0]
a4 = a3.count(4)
print(a4)


# python set
users = {'David', 'Rhoda', 'Elvis'}
print(users)
print(len(users))
print(type(users))
print('elvis'in users)


#  join set
s1 = {10, 20, 30}
s2 = {100, 200, 300, 10}
s3 = s1.union(s2)
print(s3)

s1.update(s2)
print(s1)
b1={'apple', 'mango', 'cherry', 'orange'}
b2 = {'orange', 'lime', 'apple', 'cherry'}
b1.intersectional_update(b2)
print(b1)

b3 = intersectional_update(b2)
print(b2)


c1.symmetric_difference(c2)

# python tuple

fruits = ('banana', 'pineapple', 'melon')
print(fruits)
print(type(fruits))
print(fruits[-1])
print(fruits[o:2])

# update tuples
f = list(fruits)
f(2) = 'apple'
fruits = tuple(f)
print(fruits)