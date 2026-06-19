# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 420,
    "GOOG": 175,
    "AMZN": 185
}

portfolio = {}

print("--- Stock Portfolio Tracker ---")
print("Available stocks: AAPL, TSLA, MSFT, GOOG, AMZN")

while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ")
    stock = stock.upper()
    
    if stock == "DONE":
        break
        
    if stock not in stock_prices:
        print("We don't track that stock. Please try again.")
        continue
        
    quantity_input = input("Enter how many shares you own: ")
    quantity = int(quantity_input)
    
    # Save or update portfolio
    portfolio[stock] = quantity

# Calculate totals and save to a file
print("\n--- Portfolio Summary ---")
total_investment = 0

# Open a file to write the results
file = open("portfolio_summary.txt", "w")
file.write("STOCK PORTFOLIO REPORT\n\n")

for stock in portfolio:
    shares = portfolio[stock]
    price = stock_prices[stock]
    value = shares * price
    total_investment = total_investment + value
    
    output_line = stock + ": " + str(shares) + " shares x $" + str(price) + " = $" + str(value)
    print(output_line)
    file.write(output_line + "\n")

total_line = "Total Investment Value: $" + str(total_investment)
print("--------------------------")
print(total_line)

file.write("--------------------------\n")
file.write(total_line + "\n")
file.close()

print("\nSaved report to portfolio_summary.txt")