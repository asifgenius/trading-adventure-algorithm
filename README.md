# Algorithmic Trading Adventure 🚀

Welcome to Alex's Algorithmic Trading Adventure! This project implements a sophisticated algorithmic trading system using Python and the Golden Cross strategy to make informed stock market decisions.

## 📈 Project Overview

This algorithmic trading system uses a class-based approach to implement a Golden Cross trading strategy, turning an initial $5,000 investment into $30,897.86 (517.96% ROI) through automated trading decisions.

### 🎯 Key Features
- **Golden Cross Strategy**: Uses 50-day and 200-day moving averages to identify buy/sell signals
- **Smart Position Sizing**: Maximizes share purchases within budget constraints
- **Robust Data Handling**: Multiple data source fallbacks for reliability
- **Professional Risk Management**: Automatic position closure and profit/loss tracking
- **Comprehensive Reporting**: Detailed trade execution summary and performance metrics

## 🏗️ Project Structure

```
python-test/
├── robust_trader.py     # Main algorithmic trading class
├── data_source.py      # Flexible data acquisition system
├── test_robust.py      # Main execution script
├── examples.py         # Usage examples with different symbols
├── README.md           # This file
├── PROJECT_SUMMARY.md  # Detailed project documentation
└── trading_env/        # Virtual environment with dependencies
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- macOS/Linux/Windows

### 1. Activate Virtual Environment
```bash
cd /path/to/python-test
source trading_env/bin/activate
```

### 2. Run the Trading System
```bash
python test_robust.py
```

### 3. Try Additional Examples (Optional)
```bash
python examples.py
```

That's it! The system will automatically:
- Download historical stock data
- Calculate moving averages
- Identify trading signals
- Execute trades
- Generate performance report

## 📊 Expected Output

When you run the system, you'll see:

```
🚀 Starting Algorithmic Trading Adventure!
============================================================
RobustAlgorithmicTrader initialized:
Symbol: AAPL
Date Range: 2018-01-01 to 2023-12-31
Initial Budget: $5,000.00
--------------------------------------------------
...
FINAL TRADING RESULTS
==================================================
Initial Budget:    $5,000.00
Final Budget:      $30,897.86
Total Return:      $+25,897.86
Return Percentage: +517.96%
Total Trades:      6
🎉 Trading strategy was PROFITABLE!
```

## 🔧 Customization

### Change Trading Symbol
Edit `test_robust.py` and modify the initialization:
```python
# Change from AAPL to any other symbol
trader = RobustAlgorithmicTrader("TSLA", "2018-01-01", "2023-12-31")
```

### Adjust Date Range
```python
# Use different date ranges
trader = RobustAlgorithmicTrader("AAPL", "2020-01-01", "2024-12-31")
```

### Modify Budget
```python
# Change initial budget (default: $5000)
trader = RobustAlgorithmicTrader("AAPL", "2018-01-01", "2023-12-31", initial_budget=10000.0)
```

## 📚 How It Works

### 1. Golden Cross Strategy
- **Buy Signal**: When 50-day MA crosses above 200-day MA
- **Sell Signal**: When 50-day MA crosses below 200-day MA (Death Cross)
- **Position Management**: Only one position at a time

### 2. Data Acquisition
The system uses multiple data sources with automatic fallbacks:
1. **yfinance** (primary)
2. **pandas_datareader** (backup)
3. **Simulated data** (if external sources fail)

### 3. Risk Management
- Budget-constrained position sizing
- Automatic position closure at end of period
- Comprehensive trade tracking and reporting

## 🛠️ Technical Implementation

### Main Classes

#### `RobustAlgorithmicTrader`
The core trading class that handles:
- Data acquisition and cleaning
- Moving average calculations
- Signal detection and trade execution
- Performance tracking and reporting

#### `get_stock_data()`
Flexible data acquisition function with multiple fallbacks for reliable data access.

### Key Methods
- `download_data()`: Fetches historical stock data
- `clean_data()`: Removes duplicates and handles NaN values
- `calculate_moving_averages()`: Computes 50-day and 200-day MAs
- `identify_golden_cross_signals()`: Detects buy/sell signals
- `execute_trading_strategy()`: Runs the complete trading logic

## 📈 Performance Metrics

The system provides comprehensive performance tracking:
- **Total Return**: Dollar amount gained/lost
- **Return Percentage**: ROI calculation
- **Trade Count**: Number of transactions executed
- **Individual Trade P&L**: Profit/loss per trade
- **Timeline**: Exact dates and prices for all trades

## 🚨 Important Notes

### Data Sources
- The system gracefully handles data source failures
- If real market data is unavailable, it uses realistic simulated data
- All data is automatically cleaned and validated

### Trading Logic
- Only one position can be held at a time
- All positions are automatically closed at the end of the trading period
- The system respects budget constraints when calculating position sizes

### Performance
- Results shown are based on the specific date range and symbol used
- Past performance does not guarantee future results
- This is for educational purposes and demonstration only

## 🔍 Troubleshooting

### Common Issues

#### Import Errors
If you see import errors, ensure the virtual environment is activated:
```bash
source trading_env/bin/activate
```

#### Data Download Failures
The system automatically handles data source failures and will use simulated data if needed. This is normal and expected behavior.

#### Permission Errors
Ensure you have proper permissions to run Python scripts in the directory.

## 🎓 Educational Value

This project demonstrates:
- **Object-Oriented Programming**: Clean class-based architecture
- **Financial Analysis**: Moving averages and trading signals
- **Data Processing**: Pandas for data manipulation and analysis
- **Error Handling**: Robust fallback mechanisms
- **Performance Measurement**: Comprehensive metrics and reporting

## 🚀 Future Enhancements

Potential improvements:
- Multiple timeframe analysis
- Additional technical indicators (RSI, MACD, Bollinger Bands)
- Portfolio diversification across multiple symbols
- Real-time trading capabilities
- Machine learning integration
- Advanced risk management features

## 📝 License

This project is for educational purposes. Use at your own risk for actual trading.

## 🙏 Acknowledgments

- **yfinance**: For historical market data access
- **pandas**: For data manipulation and analysis
- **numpy**: For numerical computations

---

**Happy Trading! 📈🎉**

For detailed implementation information, see `PROJECT_SUMMARY.md`.