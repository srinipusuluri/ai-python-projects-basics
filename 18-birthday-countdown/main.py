from datetime import date  # Standard-library date class
month = int(input("Birthday month (1-12): "))  # Read month
day = int(input("Birthday day: "))  # Read day
today = date.today()  # Get today's date
birthday = date(today.year, month, day)  # Create this year's birthday
if birthday < today:  # If birthday has already passed
    birthday = date(today.year + 1, month, day)  # Use next year
days_left = (birthday - today).days  # Date subtraction gives a day count
print("Days until birthday:", days_left)
