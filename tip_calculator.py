
print("Welcome to the tip calculator:")
bill=float(input("enter the total bill:"))
tip=int(input("How much percentage tip you want to give 10 ,12 or 15 :"))
people=int(input("How many people are there to split:"))
tip_percent=tip/100
total_tip=bill*tip_percent
bill_to_pay=(total_tip+bill)/people
print(f'Each person should pay:{bill_to_pay}')