# QN.4

total_items = int(input("Enter total number of items: "))

prices = []

for i in range(total_items):
    price = float(input("Enter price of item " + str(i + 1) + ": "))
    prices.append(price)

total_cost = sum(prices)

print("Total cost of all items =", total_cost)
