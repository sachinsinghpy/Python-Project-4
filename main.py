



def calculate_minutes(age):
    Days_in_year = 365.25

    hours_in_day = 24

    minutes_in_hour = 60

    total_days = age * Days_in_year
    total_hour = total_days * hours_in_day
    total_minute = total_hour * minutes_in_hour

    return round(total_hour),round(total_hour),round(total_minute)

while True:
    try:
        age = float(input("Enter your age:"))
        days , hours , minutes = calculate_minutes(age)

        print("\nYou are approx:")

        print(f" - {days} days old")
        print(f" - {hours} hours old")
        print(f" - {minutes} minutes old")

        again = input("Would you like to try again? (y/n) ").strip().lower()
        if again != 'y':
            print("Good bye")
            break
    except:
        print("Please enter a valid number for age")