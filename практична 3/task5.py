day = 12
month = 1
year = 2008

if year <= 0:
    print("Date is invalid: year must be positive")
elif month < 1 or month > 12:
    print("Date is invalid: incorrect month")
else:
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        february = 29
    else:
        february = 28

    if month == 2:
        max_days = february
    elif month in [4, 6, 9, 11]:
        max_days = 30
    else:
        max_days = 31

    if day < 1 or day > max_days:
        print("Date is invalid: incorrect day")
    else:
        print("Date is valid")
