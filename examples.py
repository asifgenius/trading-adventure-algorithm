from robust_trader import RobustAlgorithmicTrader

def main():
    print(" Algorithmic Trading Adventure - Usage Examples")
    print("=" * 60)
    
    print("\n Example 1: Basic AAPL Trading (2018-2023)")
    print("-" * 50)
    trader1 = RobustAlgorithmicTrader("AAPL", "2018-01-01", "2023-12-31")
    results1 = trader1.run_complete_strategy()
    
    print(f"Results: ${results1['total_return']:+,.2f} ({results1['return_percentage']:+.2f}%)")
    
    print("\n\n Example 2: Tesla Trading (2020-2022)")
    print("-" * 50)
    trader2 = RobustAlgorithmicTrader("TSLA", "2020-01-01", "2022-12-31", initial_budget=3000.0)
    results2 = trader2.run_complete_strategy()
    
    print(f"Results: ${results2['total_return']:+,.2f} ({results2['return_percentage']:+.2f}%)")
    
    print("\n\n Example 3: Microsoft Trading with $10K budget")
    print("-" * 50)
    trader3 = RobustAlgorithmicTrader("MSFT", "2019-01-01", "2023-12-31", initial_budget=10000.0)
    results3 = trader3.run_complete_strategy()
    
    print(f"Results: ${results3['total_return']:+,.2f} ({results3['return_percentage']:+.2f}%)")
    
    print("\n" + "=" * 60)
    print(" All examples completed successfully!")
    print(" Modify the symbols, dates, and budgets to experiment further!")

if __name__ == "__main__":
    main()