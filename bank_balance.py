import sys

# Jenkins passes parameters as command-line arguments
# Format:
# python bank_balance_param.py INITIAL_BAL DEPOSIT

initial_balance = float(sys.argv[1])
deposit_amount = float(sys.argv[2])

updated_balance = initial_balance + deposit_amount

print("Initial Balance:", initial_balance)
print("Deposit Amount:", deposit_amount)
print("Updated Account Balance:", updated_balance)
