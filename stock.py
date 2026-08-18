# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 420,
    "AMZN": 180
}

portfolio = {}
total_investment = 0

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available. Please choose from the available stocks.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            continue

        investment = stock_prices[stock] * quantity
        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_investment += investment

        print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")
    except ValueError:
        print("Please enter a valid whole number.")

print("\n=== Portfolio Summary ===")

if not portfolio:
    print("No stocks were added.")
else:
    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

    print(f"\nTotal Investment Value: ${total_investment}")

    # Optional: save the result to a text file
    save = input("\nDo you want to save the result to a .txt file? (yes/no): ").lower()

    if save == "yes":
        with open("portfolio.txt", "w") as file:
            file.write("Stock Portfolio Summary\n")
            file.write("=======================\n")

            for stock, quantity in portfolio.items():
                value = stock_prices[stock] * quantity
                file.write(
                    f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}\n"
                )

            file.write(f"\nTotal Investment Value: ${total_investment}\n")

        print("Portfolio saved successfully as portfolio.txt")

print("\nThank you for using Stock Portfolio Tracker!")