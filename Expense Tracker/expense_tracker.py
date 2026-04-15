expenses = []

while True:
    item = input("Enter expense name: ")
    if item.lower() == 'done':
        break
    amount = float(input("Enter ecpense amount: "))
    expenses.append((item, amount))

    total = 0

    print("\nYour expenses:")
    for item, amount in expenses:
        print(f"{item}: ${amount}")
        total += amount
        print (f"\nTotal expenses: ${total}")
