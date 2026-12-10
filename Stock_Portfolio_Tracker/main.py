
# ==========================================
# STOCK PORTFOLIO TRACKER
# CodeAlpha Internship - Task 2
# ==========================================

import csv
import io

# 1. HARDCODED STOCK PRICE DICTIONARY

stock_prices = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 420.0,
    "AMZN": 190.0
}

# 2. PORTFOLIO STORAGE

def create_portfolio():
    return []

# 3. ADD STOCK TO PORTFOLIO

def add_stock(
    portfolio,
    company_name,
    price,
    quantity,
    symbol="",
    currency="INR"
):

    company_name = company_name.strip()
    symbol = symbol.strip().upper()
    currency = currency.strip().upper()

    # Validate company name
    if not company_name:
        raise ValueError("Please enter a company name.")

    # Validate stock price
    if price <= 0:
        raise ValueError("Stock price must be greater than zero.")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    # Validate currency
    if not currency:
        raise ValueError("Please select a currency.")

    # Use company name as identifier if symbol is not provided
    stock_identifier = symbol if symbol else company_name.upper()

    # Add manually entered stock price to dictionary
    stock_prices[stock_identifier] = price

    # Calculate individual investment
    investment = price * quantity

    # Store stock details
    stock = {
        "Company": company_name,
        "Symbol": symbol if symbol else "Not provided",
        "Price": price,
        "Quantity": quantity,
        "Currency": currency,
        "Investment": investment
    }

    portfolio.append(stock)

    return stock

# 4. CALCULATE TOTAL INVESTMENT

def calculate_investment(portfolio):

    results = []
    total_by_currency = {}

    for stock in portfolio:

        investment = (
            stock["Price"] * stock["Quantity"]
        )

        result = {
            "Company": stock["Company"],
            "Symbol": stock["Symbol"],
            "Price": stock["Price"],
            "Quantity": stock["Quantity"],
            "Currency": stock["Currency"],
            "Investment": investment
        }

        results.append(result)

        currency = stock["Currency"]

        if currency not in total_by_currency:
            total_by_currency[currency] = 0

        total_by_currency[currency] += investment

    return results, total_by_currency

# 5. GENERATE TEXT REPORT

def generate_txt_report(portfolio):

    results, totals = calculate_investment(portfolio)

    report = []
    report.append("STOCK PORTFOLIO TRACKER")
    report.append("=" * 45)
    report.append("")

    for stock in results:

        report.append(
            f"Company: {stock['Company']}"
        )

        report.append(
            f"Symbol: {stock['Symbol']}"
        )

        report.append(
            f"Price: {stock['Price']:.2f} "
            f"{stock['Currency']}"
        )

        report.append(
            f"Quantity: {stock['Quantity']}"
        )

        report.append(
            f"Investment: {stock['Investment']:.2f} "
            f"{stock['Currency']}"
        )

        report.append("-" * 45)

    report.append("")
    report.append("TOTAL INVESTMENT")

    for currency, total in totals.items():

        report.append(
            f"{currency}: {total:.2f}"
        )

    return "\n".join(report)

# 6. GENERATE CSV REPORT

def generate_csv_report(portfolio):

    results, totals = calculate_investment(portfolio)

    output = io.StringIO()

    fieldnames = [
        "Company",
        "Symbol",
        "Price",
        "Quantity",
        "Currency",
        "Investment"
    ]

    writer = csv.DictWriter(
        output,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(results)

    return output.getvalue()

# 7. CLEAR PORTFOLIO

def clear_portfolio(portfolio):

    portfolio.clear()

    return portfolio