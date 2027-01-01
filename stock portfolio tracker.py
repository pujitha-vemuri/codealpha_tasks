# Stock Portfolio Tracker - Calculates total stock investment
prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140}

total = 0

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in prices:
        value = prices[name] * qty
        total += value
        print("Investment:", value)
    else:
        print("Stock not available")

print("Total Investment:", total)