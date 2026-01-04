principle = 0
time = 0
rate = 0 

while principle <= 0:
    principle = int(input("Enter your Principle: "))

    if principle <= 0 :
            print("Your amount must be greater than 0")
while time <= 0:
    time = float(input("Enter your time: "))

    if time <= 0 :
            print("Your time must be in months")
while rate <= 0:
    rate = float(input("Enter your rate: "))

    if rate <= 0 :
            print("Your rate must be in months")
            
total_amount = principle * pow((1 + rate/100),time)

print("your compounded interest is ", total_amount, ":)")

net_amount = principle * total_amount
print(f"So according to your principle, rate and interest your total payable amount would be {total_amount} in {time} years")

