print("Welcome to the tip calculator.")
total_bill = input("What was the total bill? #")
#convert the bill input to float
bill_total = float(total_bill)
tip = input("What percentage tip would you like to give? 10, 12, or 15?")
#converting tip to float and divide by 100
tip_convt = float(tip) / 100
total = bill_total * (tip_convt)
total_new = bill_total + total
print(total_new)
#share among people
share = input("How many people to split the bill? ")
share_new = float(share)
real_total = total_new / share_new
real = (round(real_total, 2))
print(f"Each person should pay: #{real}")
