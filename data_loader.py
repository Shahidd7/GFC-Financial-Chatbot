# data_loader.py
"""Handles all data loading, cleaning, and feature engineering."""

import pandas as pd


class DataLoader:
    def __init__(self, filepath):
        self.filepath = filepath
        self.df = None
        self._load()
        self._engineer_features()
    
    def _load(self):
        """Load raw CSV data."""
        self.df = pd.read_csv(self.filepath)
        self.df = self.df.sort_values(
            ['Company', 'Fiscal_Year']
        ).reset_index(drop=True)
    
    def _engineer_features(self):
        """Calculate growth rates and ratios."""
        # YoY Growth
        self.df['Revenue_Growth_Pct'] = (
            self.df.groupby('Company')['Total_Revenue']
            .pct_change() * 100
        ).round(2)
        
        self.df['NetIncome_Growth_Pct'] = (
            self.df.groupby('Company')['Net_Income']
            .pct_change() * 100
        ).round(2)
        
        # Profitability ratios
        self.df['Net_Margin_Pct'] = (
            self.df['Net_Income'] / self.df['Total_Revenue'] * 100
        ).round(2)
        
        self.df['ROA_Pct'] = (
            self.df['Net_Income'] / self.df['Total_Assets'] * 100
        ).round(2)
        
        # Leverage
        self.df['Debt_to_Assets_Pct'] = (
            self.df['Total_Liabilities'] / self.df['Total_Assets'] * 100
        ).round(2)
        
        # Cash flow efficiency
        self.df['CashFlow_Margin_Pct'] = (
            self.df['Cash_Flow_Operations'] / self.df['Total_Revenue'] * 100
        ).round(2)
    
    def get_company_data(self, company, year=2025):
        """Return all metrics for a specific company and year."""
        result = self.df[
            (self.df['Company'] == company) & 
            (self.df['Fiscal_Year'] == year)
        ]
        return result.iloc[0].to_dict() if not result.empty else None
    
    def get_all_companies_year(self, year=2025):
        """Return data for all companies in a specific year."""
        return self.df[self.df['Fiscal_Year'] == year]
    
    def get_metric(self, company, year, metric):
        """Get a single metric value."""
        row = self.df[
            (self.df['Company'] == company) & 
            (self.df['Fiscal_Year'] == year)
        ]
        return row[metric].values[0] if not row.empty else None