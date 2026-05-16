import csv

# Hardcoded stock prices dictionary
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 420,
    "META": 510,
    "NFLX": 650,
}

def display_available_stocks():
    print("\nAvailable Stocks:")
    print(f"{'Symbol':<10} {'Price ($)'}")
    print("-" * 20)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10} ${price}")

def get_portfolio():
    portfolio = {}
    print("\nEnter stock name and quantity (type 'done' to finish):")

    while True:
        stock = input("Stock symbol: ").strip().upper()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"  '{stock}' not found. Available: {', '.join(STOCK_PRICES.keys())}")
            continue

        try:
            qty = int(input(f"Quantity of {stock}: ").strip())
            if qty <= 0:
                print("  Quantity must be a positive number.")
                continue
        except ValueError:
            print("  Please enter a valid number.")
            continue

        if stock in portfolio:
            portfolio[stock] += qty
        else:
            portfolio[stock] = qty

    return portfolio

def calculate_total(portfolio):
    total = 0
    print("\n--- Portfolio Summary ---")
    print(f"{'Stock':<10} {'Qty':<8} {'Price':<10} {'Value'}")
    print("-" * 40)

    for stock, qty in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * qty
        total += value
        print(f"{stock:<10} {qty:<8} ${price:<9} ${value}")

    print("-" * 40)
    print(f"{'Total Investment:':<28} ${total}")
    return total

def save_results(portfolio, total, filename):
    ext = filename.split(".")[-1].lower()

    if ext == "csv":
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price ($)", "Value ($)"])
            for stock, qty in portfolio.items():
                price = STOCK_PRICES[stock]
                writer.writerow([stock, qty, price, price * qty])
            writer.writerow(["", "", "Total", total])
    else:
        with open(filename, "w") as f:
            f.write("Portfolio Summary\n")
            f.write("=" * 40 + "\n")
            f.write(f"{'Stock':<10} {'Qty':<8} {'Price':<10} {'Value'}\n")
            f.write("-" * 40 + "\n")
            for stock, qty in portfolio.items():
                price = STOCK_PRICES[stock]
                f.write(f"{stock:<10} {qty:<8} ${price:<9} ${price * qty}\n")
            f.write("-" * 40 + "\n")
            f.write(f"Total Investment: ${total}\n")

    print(f"\nResults saved to '{filename}'")

def main():
    print("=== Stock Portfolio Tracker ===")
    display_available_stocks()

    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    total = calculate_total(portfolio)

    save = input("\nSave results to a file? (y/n): ").strip().lower()
    if save == "y":
        filename = input("Enter filename (e.g. portfolio.txt or portfolio.csv): ").strip()
        if "." not in filename:
            filename += ".txt"
        save_results(portfolio, total, filename)

    print("\nThank you for using the Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()