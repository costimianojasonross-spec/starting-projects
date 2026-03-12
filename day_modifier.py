year = input("year:")
if int(year) % 4 == 0:
    x = 1
else:
    x = 2
month = input("month:")
if month == "1":
    y = 0
elif month == "2":
    y = 3
elif month == "3":
    y = 3
elif month == "4":
    y = 6
elif month == "5":
    y = 1
elif month == "6":
    y = 4
elif month == "7":
    y = 6
elif month == "8":
    y = 2
elif month == "9":
    y = 5
elif month == "10":
    y = 0
elif month == "11":
    y = 3
elif month == "12":
    y = 5
day = input("day:")
w = int(day) % 7
z = int(year) % 7
v = (y + z + w)
if v > 7:
    v = v - 7
else:
    v = v
if month == "1":
    v = v
elif month == "2":
    v = v
elif month == "3":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "4":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "5":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "6":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "7":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "8":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "9":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "10":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "11":
    if x == 1:
        v = v + 1
    else:
        v = v
elif month == "12":
    if x == 1:
        v = v + 1
    else:
        v = v
if v == 0:
    print("sunday")
elif v == 1:
    print("monday")
elif v == 2:
    print("tuesday")
elif v == 3:
    print("wednesday")
elif v == 4:
    print("thursday")
elif v == 5:
    print("friday")
elif v == 6:
    print("saturday")
