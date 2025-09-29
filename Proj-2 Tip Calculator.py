print("Welcome to the tip calculator.")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage of tip would you like to give? 10, 12 or 15?"))
people = int(input("In how many people would you like to split the bill?"))
bill_with_tip = bill/100 * bill + bill
print(bill_with_tip)


