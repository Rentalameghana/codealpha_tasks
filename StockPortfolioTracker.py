
# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

print("📈 Stock Portfolio Tracker")

stock_name = input("Enter Stock Name (AAPL/TSLA/GOOG/MSFT): ").upper()

if stock_name in stocks:
    quantity = int(input("Enter Quantity: "))

    total_value = stocks[stock_name] * quantity

    print("\n----- Portfolio Summary -----")
    print("Stock:", stock_name)
    print("Price per Share: $", stocks[stock_name])
    print("Quantity:", quantity)
    print("Total Investment Value: $", total_value)

    # Save result in a text file
    with open("portfolio.txt", "w") as file:
        file.write(f"Stock: {stock_name}\n")
        file.write(f"Price per Share: ${stocks[stock_name]}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Investment Value: ${total_value}\n")

    print("\n✅ Portfolio saved to portfolio.txt")

else:
    print("❌ Stock not found!")