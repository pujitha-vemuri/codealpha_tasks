# Stock Portfolio Tracker - Calculates total stock investment
portfolio = {}

name = input("Stock name: ")
qty = int(input("Quantity: "))
price = float(input("Price: "))

portfolio[name] = qty * price

print("\nStock Portfolio:")
print(portfolio)
print("Total Investment:", sum(portfolio.values()))