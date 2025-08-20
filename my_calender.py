import calendar

print(calendar.month(2025,7))

year =  calendar.calendar(2025)
print(year)

# checking leap year
print(calendar.isleap(2024))

# numbers of leap years  between 2000-2025 
print(calendar.leapdays(2000, 2025))

# return day of the week in int, where monday is 0 and Sun is 6
print(calendar.weekday(2025, 7, 2))