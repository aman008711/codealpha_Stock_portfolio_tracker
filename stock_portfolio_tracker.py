import csv
import os

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 310,
    "GOOGL": 135,
    "AMZN": 145,
}


def get_stock_symbol():
    while True:
        symbol = input("Enter stock symbol (or press Enter to finish): ").strip().upper()
        if not symbol:
            return None
        if symbol in STOCK_PRICES:
            return symbol
        print(f"Unknown symbol '{symbol}'. Available: {', '.join(STOCK_PRICES.keys())}")


def get_quantity(symbol):
    while True:
        value = input(f"Enter quantity for {symbol}: ").strip()
        if not value:
            print("Quantity is required.")
            continue
        try:
            quantity = float(value)
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
            return quantity
        except ValueError:
            print("Please enter a valid number.")


def save_results(results, filename):
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    if ext == ".csv":
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["Symbol", "Quantity", "Price", "Investment"])
            for row in results:
                writer.writerow(row)
    else:
        with open(filename, "w", encoding="utf-8") as txtfile:
            txtfile.write("Stock Portfolio Tracker Results\n")
            txtfile.write("Symbol\tQuantity\tPrice\tInvestment\n")
            for symbol, quantity, price, investment in results:
                txtfile.write(f"{symbol}\t{quantity}\t{price}\t{investment}\n")

    print(f"Results saved to {filename}")


def main():
    print("Stock Portfolio Tracker")
    print("Available stock prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol}: ${price}")
    print()

    portfolio = []
    while True:
        symbol = get_stock_symbol()
        if symbol is None:
            break
        quantity = get_quantity(symbol)
        price = STOCK_PRICES[symbol]
        investment = quantity * price
        portfolio.append((symbol, quantity, price, investment))

    if not portfolio:
        print("No stocks entered. Exiting.")
        return

    total_investment = sum(item[3] for item in portfolio)
    print("\nPortfolio Summary")
    for symbol, quantity, price, investment in portfolio:
        print(f"  {symbol}: {quantity} shares × ${price} = ${investment:,.2f}")
    print(f"Total investment: ${total_investment:,.2f}")

    choice = input("Save results to file? (y/n): ").strip().lower()
    if choice == "y":
        filename = input("Enter filename (e.g. portfolio.txt or portfolio.csv): ").strip()
        if filename:
            save_results(portfolio, filename)
        else:
            print("No filename provided; skipping save.")


if __name__ == "__main__":
    main()
