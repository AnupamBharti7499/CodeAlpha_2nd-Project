import os


STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 175,
    "MSFT": 400
}

def stock_tracker():
    portfolio = {}
    total_investment = 0
    
    print("--- 📈 Welcome to Simple Stock Portfolio Tracker 📈 ---")
    print(f"Available Stocks and Prices: {STOCK_PRICES}\n")
    
    
    while True:
        stock_name = input("Enter Stock Name (e.g., AAPL, TSLA) or type 'stop' to finish: ").upper().strip()
        
        if stock_name == 'STOP':
            break
            
        
        if stock_name not in STOCK_PRICES:
            print(f"❌ Sorry, '{stock_name}' ka price list me nahi hai. Dobara try karein.\n")
            continue
            
        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("❌ Quantity 0 se zyada honi chahiye!\n")
                continue
        except ValueError:
            print("❌ Please ek valid number enter karein!\n")
            continue
            
        
        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity
            
        print(f"✅ Added {quantity} shares of {stock_name}.\n")


    if not portfolio:
        print("⚠️ Aapne portfolio me koi stock add nahi kiya.")
        return

    
    print("\n📊 --- YOUR PORTFOLIO SUMMARY ---")
    print("-" * 40)
    print(f"{'Stock':<10}{'Quantity':<10}{'Price':<10}{'Total Value':<10}")
    print("-" * 40)
    
    report_text = "--- YOUR PORTFOLIO SUMMARY ---\n"
    
    for stock, qty in portfolio.items():
        price = STOCK_PRICES[stock]
        stock_total = qty * price
        total_investment += stock_total
        
        row = f"{stock:<10}{qty:<10}${price:<10}${stock_total:<10}"
        print(row)
        report_text += row + "\n"
        
    print("-" * 40)
    final_total_line = f"Total Investment Value: ${total_investment}"
    print(final_total_line)
    report_text += "-" * 40 + "\n" + final_total_line + "\n"

    
    save_choice = input("\n💾 Kya aap is report ko .txt file me save karna chahte hain? (yes/no): ").lower().strip()
    if save_choice == 'yes' or save_choice == 'y':
        file_name = "portfolio_report.txt"
        with open(file_name, "w") as file:
            file.write(report_text)
        print(f"🎉 Report successfully save ho gayi hai '{file_name}' naam se!")
    else:
        print("👍 Report save nahi ki gayi.")


if __name__ == "__main__":
    stock_tracker()
