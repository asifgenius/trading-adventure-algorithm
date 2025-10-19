try:
    import yfinance as yf
    USE_YFINANCE = True
    print(" Using yfinance for data")
except Exception as e:
    print(f" yfinance not available: {e}")
    try:
        import pandas_datareader as pdr
        from datetime import datetime
        USE_YFINANCE = False
        print(" Using pandas_datareader as backup")
    except ImportError:
        print(" No data source available. Installing pandas_datareader...")
        import subprocess
        subprocess.check_call(['pip', 'install', 'pandas_datareader'])
        import pandas_datareader as pdr
        USE_YFINANCE = False
        print(" pandas_datareader installed and ready")

import pandas as pd
import numpy as np

def get_stock_data(symbol, start_date, end_date):
    """Get stock data using available data source"""
    if USE_YFINANCE:
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(start=start_date, end=end_date)
            return data
        except Exception as e:
            print(f"yfinance failed: {e}")
            print("Falling back to simulated data...")
            return create_simulated_data(symbol, start_date, end_date)
    else:
        try:
            data = pdr.get_data_yahoo(symbol, start=start_date, end=end_date)
            return data
        except Exception as e:
            print(f"pandas_datareader failed: {e}")
            print("Using simulated data...")
            return create_simulated_data(symbol, start_date, end_date)

def create_simulated_data(symbol, start_date, end_date):
    """Create simulated stock data for demonstration"""
    print(f"Creating simulated data for {symbol}")
    
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    date_range = date_range[date_range.weekday < 5]  
    np.random.seed(42)  
    initial_price = 150.0
    n_days = len(date_range)
    returns = np.random.normal(0.0005, 0.02, n_days)  
    returns[0] = 0
    trend = np.linspace(0, 0.5, n_days)  
    volatility = np.abs(np.sin(np.linspace(0, 4*np.pi, n_days))) * 0.01
    returns = returns + trend/n_days + volatility * np.random.normal(0, 1, n_days)
    price_multipliers = np.exp(np.cumsum(returns))
    prices = initial_price * price_multipliers
    data = pd.DataFrame(index=date_range)
    data['Close'] = prices   
    data['Open'] = data['Close'].shift(1).fillna(initial_price) * (1 + np.random.normal(0, 0.002, n_days))   
    daily_range = np.abs(np.random.normal(0.02, 0.01, n_days))
    data['High'] = data[['Open', 'Close']].max(axis=1) * (1 + daily_range/2)
    data['Low'] = data[['Open', 'Close']].min(axis=1) * (1 - daily_range/2) 
    data['Volume'] = np.random.randint(50000000, 200000000, n_days)
    
    print(f"Generated {len(data)} days of simulated data")
    print(f"Price range: ${data['Close'].min():.2f} - ${data['Close'].max():.2f}")
    
    return data

if __name__ == "__main__":
    test_data = get_stock_data("AAPL", "2023-01-01", "2023-12-31")
    print(f" Got {len(test_data)} days of data")
    print(f"Latest close: ${test_data['Close'].iloc[-1]:.2f}")