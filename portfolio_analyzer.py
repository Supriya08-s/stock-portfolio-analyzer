
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ================== CONFIG ==================
tickers = ['RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'AAPL', 'MSFT']
weights = [0.25, 0.20, 0.20, 0.15, 0.10, 0.10]   # Must sum to 1.0

def analyze_portfolio():
    print("Fetching stock data...\n")
    data = {}
    for ticker in tickers:
        stock = yf.Ticker(ticker)
        hist = stock.history(period="1y")
        data[ticker] = hist['Close']
    
    df = pd.DataFrame(data)
    returns = df.pct_change().dropna()
    
    # Portfolio performance
    portfolio_returns = returns.dot(weights)
    
    print("=== PORTFOLIO ANALYSIS REPORT ===")
    print(f"Period          : 1 Year")
    print(f"Total Return    : {portfolio_returns.sum():.2%}")
    print(f"Annual Volatility: {portfolio_returns.std() * (252**0.5):.2%}")
    print(f"Sharpe Ratio (assumed risk-free 4%) : {(portfolio_returns.mean()*252 - 0.04) / (portfolio_returns.std()* (252**0.5)):.2f}")
    
    print("\nIndividual Stock Returns:")
    stock_returns = (df.iloc[-1] / df.iloc[0] - 1) * 100
    print(stock_returns.sort_values(ascending=False))
    
    # Save Chart
    plt.figure(figsize=(12, 6))
    plt.plot(df)
    plt.title('Stock Price Trends (Last 1 Year)')
    plt.xlabel('Date')
    plt.ylabel('Price (INR/USD)')
    plt.legend(tickers)
    plt.grid(True)
    plt.savefig('portfolio_performance.png')
    print("\n✅ Chart saved as 'portfolio_performance.png'")
    
    df.to_csv('portfolio_data.csv')
    print("✅ Data saved as 'portfolio_data.csv'")

if __name__ == "__main__":
    analyze_portfolio()