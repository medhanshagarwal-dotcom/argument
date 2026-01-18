def total(bill,percent):
    print("The total bill is: ", bill+(bill*(percent/100)))
bill=float(input("Enter the bill amount: "))
tip=float(input("Enter the tip percent: "))

total(bill, tip)