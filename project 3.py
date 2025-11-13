
total_bill = float(input("Enter total bill amount: "))
amount_paid = float(input("Enter amount paid: "))

if amount_paid < total_bill:
    due = total_bill - amount_paid
    print("Amount due:", due)
else:
    print("No due amount! Bill fully paid.")
