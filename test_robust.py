from robust_trader import RobustAlgorithmicTrader

if __name__ == "__main__":
    print("Starting Algorithmic Trading Adventure!")
    print("=" * 60)
    
    trader = RobustAlgorithmicTrader("AAPL", "2018-01-01", "2023-12-31")
    
    results = trader.run_complete_strategy()
    
    trader.get_summary()
    
    print(f"\n FINAL RESULTS:")
    print(f"Portfolio Value: ${results['final_budget']:,.2f}")
    print(f"Total Profit/Loss: ${results['total_return']:+,.2f}")
    print(f"Return on Investment: {results['return_percentage']:+.2f}%")
    
    if results['return_percentage'] > 0:
        print("Alex's trading adventure was successful!")
    else:
        print("Alex learned valuable lessons from this trading experience!")
    
    print("\n" + "=" * 60)
    print("Algorithmic Trading Adventure Complete!")