import calendar

try:
    month = int(input("Enter month (1-12): "))
    year = int(input("Enter year (e.g. 2026): "))

    if 1 <= month <= 12:
        print()
        print(calendar.month(year, month))
    else:
        print("Month must be between 1 and 12.")
except ValueError:
    print("Please enter numbers only for month and year.")
