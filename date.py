import datetime
from datetime import date

# to get the current date
t = datetime.datetime.now()
print(t)

# to create the date and time yourself
x = datetime.datetime(2024,1,30,2,30,0)
print(x)

# formatting the date and time
today = datetime.datetime.now()
formatted = today.strftime('%d-%m-%Y')
print(formatted)

# getting month in name (format)
print(today.strftime("%B"))
print(today.strftime("%b"))

# year
print(today.strftime("%y"))
print(today.strftime('%Y'))

# HOUR
print(today.strftime("%H"))
print(today.strftime("%I"))

# Minutes
print(today.strftime("%M"))

# Seconds
print(today.strftime("%S"))

# MICROSECONDS
print(today.strftime("%f"))
print(today.strftime("%p"))

# date
print(today.strftime("%x"))

# time
print(today.strftime("%x"))

# time and date
print(today.strftime("%c"))

# century
print(today.strftime("%C"))

# Age Calculation
def calculate_age(birth_year ,birth_month, birth_day):
    today = date.today()
    birthdate = date(birth_year, birth_month, birth_day)
    
    # calculate age in year
    age = today.year -  birthdate.year
    
    # Adjust if birthday hasn't occured yet this year
    if(today.month, today.day) < (birthdate.month, birthdate.day):
        age -=1
        
    # day lived
    days_lived = (today - birthdate).days
    print('you are',age, "years old.")
    print("yov've lived for", days_lived, "days")
        
calculate_age(int(input('Enter birthyear:')), int(input('Enter birthmonth:')), int(input("Enter birthday")))
    
