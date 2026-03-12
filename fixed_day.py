year = int(input("year: "))
month = int(input("month: "))
day = int(input("day: "))

# Proper leap year check
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    leap = 1
else:
    leap = 0

# Month codes
codes = [0, 3, 3, 6, 1, 4, 6, 2, 5, 0, 3, 5]
y = codes[month - 1]

w = day % 7
z = year % 7

v = (y + z + w) % 7

# Adjust for leap year (ONLY Jan & Feb)
if leap == 1 and (month == 1 or month == 2):
    v = (v - 1) % 7

days = ["sunday", "monday", "tuesday", "wednesday",
        "thursday", "friday", "saturday"]

print(days[v])
