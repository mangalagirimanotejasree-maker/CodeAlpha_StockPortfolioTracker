# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 300,
    "AMZN": 190
}

print("Welcome to Stock Portfolio Tracker!")
print("\nAvailable Stocks:")

for stock, price in stocks.items():
    print(stock, ":", price)
    portfolio = {}

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
    else:
        print("Stock not available!")

print("\nYour Portfolio:")
for stock, quantity in portfolio.items():
    print(stock, ":", quantity)
    total_investment = 0

for stock, quantity in portfolio.items():
    investment = stocks[stock] * quantity
    total_investment += investment

    print(stock, "Investment:", investment)

print("\nTotal Investment Value:", total_investment)
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("---------------------\n")

    for stock, quantity in portfolio.items():
        investment = stocks[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Investment: {investment}\n")

    file.write(f"\nTotal Investment: {total_investment}\n")

print("\nPortfolio saved successfully in portfolio.txt")