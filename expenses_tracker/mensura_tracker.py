from datetime import datetime, timedelta

last_period = input("Enter the last day of your last period(DD-MM-YYYY): ")
cycle_length = int(input("Enter your avearge cycle length in days: "))
period_duration  = int(input("How many days does your period last: "))

last_period_date = datetime.strptime(last_period, "%d-%m-%Y")

next_period_date = last_period_date + timedelta(days=cycle_length)
print("your next expected period date is: ", next_period_date.strftime("%d-%m-%Y"))

period_end_date = last_period_date + timedelta(days = period_duration -1)

print("your expected period end date is: ", period_end_date.strftime("%d-%m-%Y"))