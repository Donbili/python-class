# exception handling
try:
    print("name")
except:
    print('name is not defined')
finally:
    print('we try something')
    
try:
    print(x)
except NameError:
    print('exception occurred', NameError)

try:
    num = int(input('enter a number:'))
except ValueError:
    print('not a valid mumber')
else:
    print('you entered', num)
finally:
    print('This always run')