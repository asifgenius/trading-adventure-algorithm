import pandas as pd
import numpy as np
from datetime import datetime
from data_source import get_stock_data

class RobustAlgorithmicTrader:
    
    def __init__(self, symbol, from_date, to_date, initial_budget=5000.0):

        self.symbol = symbol
        self.from_date = from_date
        self.to_date = to_date
        self.initial_budget = initial_budget
        self.current_budget = initial_budget
        self.position_open = False
        self.shares_owned = 0
        self.buy_price = 0.0
        self.total_profit_loss = 0.0
        self.trades_executed = []
        self.data = None
        self.cleaned_data = None
        
        print(f"RobustAlgorithmicTrader initialized:")
        print(f"Symbol: {self.symbol}")
        print(f"Date Range: {self.from_date} to {self.to_date}")
        print(f"Initial Budget: ${self.initial_budget:,.2f}")
        print("-" * 50)
    
    def download_data(self):
        print(f"Downloading data for {self.symbol}...")
        
        try:
            self.data = get_stock_data(self.symbol, self.from_date, self.to_date)
            
            if self.data.empty:
                raise ValueError(f"No data found for symbol {self.symbol}")
            
            print(f"Downloaded {len(self.data)} days of data")
            print(f"Date range: {self.data.index[0].strftime('%Y-%m-%d')} to {self.data.index[-1].strftime('%Y-%m-%d')}")
            
            return self.data
            
        except Exception as e:
            print(f"Error downloading data: {e}")
            raise
    
    def clean_data(self):
        if self.data is None:
            raise ValueError("No data to clean. Please download data first.")
        
        print("Cleaning data...")
        
        self.cleaned_data = self.data.copy()
        initial_count = len(self.cleaned_data)
        self.cleaned_data = self.cleaned_data[~self.cleaned_data.index.duplicated(keep='first')]
        duplicates_removed = initial_count - len(self.cleaned_data)
        nan_count = self.cleaned_data.isnull().sum().sum()
        self.cleaned_data = self.cleaned_data.fillna(method='ffill')
        
        print(f"Data cleaning complete:")
        print(f"- Duplicates removed: {duplicates_removed}")
        print(f"- NaN values forward filled: {nan_count}")
        print(f"- Final data points: {len(self.cleaned_data)}")
        
        return self.cleaned_data
    
    def calculate_moving_averages(self):
        if self.cleaned_data is None:
            raise ValueError("No cleaned data available. Please clean data first.")
        
        print("Calculating moving averages...")
        
        self.cleaned_data['MA_50'] = self.cleaned_data['Close'].rolling(window=50).mean()
        self.cleaned_data['MA_200'] = self.cleaned_data['Close'].rolling(window=200).mean()
        
        self.cleaned_data = self.cleaned_data.dropna()
        
        print(f"Moving averages calculated for {len(self.cleaned_data)} data points")
        print(f"Data available from: {self.cleaned_data.index[0].strftime('%Y-%m-%d')}")
        
        return self.cleaned_data
    
    def identify_golden_cross_signals(self):
        if self.cleaned_data is None or 'MA_50' not in self.cleaned_data.columns:
            raise ValueError("Moving averages not calculated. Please calculate moving averages first.")
        
        print("Identifying golden cross signals...")
        
        self.cleaned_data['MA_diff'] = self.cleaned_data['MA_50'] - self.cleaned_data['MA_200']
        
        self.cleaned_data['MA_diff_prev'] = self.cleaned_data['MA_diff'].shift(1)
        
        self.cleaned_data['golden_cross'] = (
            (self.cleaned_data['MA_diff'] > 0) & 
            (self.cleaned_data['MA_diff_prev'] <= 0)
        )
        
        self.cleaned_data['death_cross'] = (
            (self.cleaned_data['MA_diff'] < 0) & 
            (self.cleaned_data['MA_diff_prev'] >= 0)
        )
        
        golden_crosses = self.cleaned_data['golden_cross'].sum()
        death_crosses = self.cleaned_data['death_cross'].sum()
        
        print(f"Golden crosses identified: {golden_crosses}")
        print(f"Death crosses identified: {death_crosses}")
        
        return self.cleaned_data
    
    def execute_trading_strategy(self):
        if self.cleaned_data is None:
            raise ValueError("No data available for trading strategy execution.")
        
        print("Executing trading strategy...")
        print("=" * 50)
        
        for date, row in self.cleaned_data.iterrows():
            current_price = row['Close']
            
            if row['golden_cross'] and not self.position_open:
                self._execute_buy(date, current_price)
            
            elif row['death_cross'] and self.position_open:
                self._execute_sell(date, current_price)
        
        if self.position_open:
            last_date = self.cleaned_data.index[-1]
            last_price = self.cleaned_data.iloc[-1]['Close']
            print(f"\nForce closing position on last trading day...")
            self._execute_sell(last_date, last_price, force_close=True)
        
        return self._calculate_performance_metrics()
    
    def _execute_buy(self, date, price):
        if self.position_open:
            return
        
        max_shares = int(self.current_budget // price)
        
        if max_shares > 0:
            cost = max_shares * price
            self.shares_owned = max_shares
            self.buy_price = price
            self.current_budget -= cost
            self.position_open = True
            
            trade_info = {
                'date': date,
                'action': 'BUY',
                'shares': max_shares,
                'price': price,
                'cost': cost,
                'remaining_budget': self.current_budget
            }
            self.trades_executed.append(trade_info)
            
            print(f" BUY  | {date.strftime('%Y-%m-%d')} | {max_shares:,} shares @ ${price:.2f} | Cost: ${cost:,.2f}")
    
    def _execute_sell(self, date, price, force_close=False):
        if not self.position_open:
            return
        
        proceeds = self.shares_owned * price
        profit_loss = proceeds - (self.shares_owned * self.buy_price)
        self.current_budget += proceeds
        self.total_profit_loss += profit_loss
        
        trade_info = {
            'date': date,
            'action': 'SELL' if not force_close else 'FORCE_SELL',
            'shares': self.shares_owned,
            'price': price,
            'proceeds': proceeds,
            'profit_loss': profit_loss,
            'total_budget': self.current_budget
        }
        self.trades_executed.append(trade_info)
        
        action_symbol = " " if not force_close else " "
        action_text = "SELL" if not force_close else "FORCE SELL"
        
        print(f"{action_symbol} {action_text} | {date.strftime('%Y-%m-%d')} | {self.shares_owned:,} shares @ ${price:.2f} | "
              f"Proceeds: ${proceeds:,.2f} | P&L: ${profit_loss:+,.2f}")
        
        self.shares_owned = 0
        self.buy_price = 0.0
        self.position_open = False
    
    def _calculate_performance_metrics(self):
        total_return = self.current_budget - self.initial_budget
        return_percentage = (total_return / self.initial_budget) * 100
        
        results = {
            'initial_budget': self.initial_budget,
            'final_budget': self.current_budget,
            'total_return': total_return,
            'return_percentage': return_percentage,
            'total_trades': len(self.trades_executed),
            'trades_executed': self.trades_executed
        }
        
        print("=" * 50)
        print("FINAL TRADING RESULTS")
        print("=" * 50)
        print(f"Initial Budget:    ${self.initial_budget:,.2f}")
        print(f"Final Budget:      ${self.current_budget:,.2f}")
        print(f"Total Return:      ${total_return:+,.2f}")
        print(f"Return Percentage: {return_percentage:+.2f}%")
        print(f"Total Trades:      {len(self.trades_executed)}")
        
        if return_percentage > 0:
            print(" Trading strategy was PROFITABLE!")
        else:
            print(" Trading strategy resulted in a LOSS.")
        
        return results
    
    def run_complete_strategy(self):
        try:
            self.download_data()
            self.clean_data()
            self.calculate_moving_averages()
            self.identify_golden_cross_signals()
            results = self.execute_trading_strategy()
            return results
            
        except Exception as e:
            print(f"Error in trading strategy execution: {e}")
            raise
    
    def get_summary(self):
        if not self.trades_executed:
            print("No trades have been executed yet.")
            return
        
        print("\n" + "=" * 80)
        print("TRADE EXECUTION SUMMARY")
        print("=" * 80)
        
        for i, trade in enumerate(self.trades_executed, 1):
            date_str = trade['date'].strftime('%Y-%m-%d')
            
            if trade['action'] in ['BUY']:
                print(f"{i:2d}. {trade['action']:10} | {date_str} | {trade['shares']:,} shares @ ${trade['price']:.2f} | "
                      f"Cost: ${trade['cost']:,.2f}")
            else:
                print(f"{i:2d}. {trade['action']:10} | {date_str} | {trade['shares']:,} shares @ ${trade['price']:.2f} | "
                      f"Proceeds: ${trade['proceeds']:,.2f} | P&L: ${trade['profit_loss']:+,.2f}")
        
        print("=" * 80)