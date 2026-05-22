day = int(input())
month = int(input())
year = int(input())

def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

def days_in_month(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if is_leap_year(year) else 28
    else:
        return 0  # Invalid month

if year <= 0 or month < 1 or month > 12:
    print("Invalid Date")
else:
    max_days = days_in_month(month, year)
    if day < 1 or day > max_days:
        print("Invalid Date")
    else:
        # Increment date
        day += 1
        if day > max_days:
            day = 1
            month += 1
            if month > 12:
                month = 1
                year += 1
        
        # Print in DD-MM-YYYY format with leading zeros
        print(f"{day:02d}-{month:02d}-{year}")