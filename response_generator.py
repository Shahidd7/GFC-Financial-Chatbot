# response_generator.py
"""Generates human-readable responses based on intent and data."""


class ResponseGenerator:
    def __init__(self, data_loader):
        self.data = data_loader
    
    def revenue_response(self, company):
        """Generate revenue answer for a specific company."""
        if not company:
            return "Please specify a company: Microsoft, Apple, or Tesla."
        
        fy25 = self.data.get_metric(company, 2025, 'Total_Revenue')
        fy24 = self.data.get_metric(company, 2024, 'Total_Revenue')
        growth = self.data.get_metric(company, 2025, 'Revenue_Growth_Pct')
        
        direction = "up" if growth > 0 else "down"
        
        return (
            f"{company}'s total revenue in FY2025 was ${fy25:,.0f} million, "
            f"{direction} {abs(growth):.1f}% from FY2024."
        )
    
    def income_response(self, company):
        """Generate net income answer."""
        if not company:
            return "Please specify a company: Microsoft, Apple, or Tesla."
        
        fy25 = self.data.get_metric(company, 2025, 'Net_Income')
        fy24 = self.data.get_metric(company, 2024, 'Net_Income')
        growth = self.data.get_metric(company, 2025, 'NetIncome_Growth_Pct')
        
        direction = "increase" if growth > 0 else "decrease"
        
        # Add warning for significant declines
        warning = ""
        if growth < -20:
            warning = " This signals a significant profitability challenge."
        
        return (
            f"{company}'s net income in FY2025 was ${fy25:,.0f} million, "
            f"an {direction} of {abs(growth):.1f}% year-over-year.{warning}"
        )
    
    def margin_response(self):
        """Compare net margins across all three companies."""
        fy25 = self.data.get_all_companies_year(2025)
        
        lines = ["FY2025 Net Margin Comparison:"]
        for _, row in fy25.iterrows():
            label = ""
            if row['Net_Margin_Pct'] > 30:
                label = " (best-in-class)"
            elif row['Net_Margin_Pct'] > 15:
                label = " (strong)"
            else:
                label = " (concerning)"
            
            lines.append(
                f"  • {row['Company']}: {row['Net_Margin_Pct']:.2f}%{label}"
            )
        
        return "\n".join(lines)
    
    def most_profitable_response(self):
        """Identify the most profitable company."""
        fy25 = self.data.get_all_companies_year(2025)
        top = fy25.loc[fy25['Net_Income'].idxmax()]
        
        return (
            f"In FY2025, {top['Company']} was the most profitable "
            f"with a net income of ${top['Net_Income']:,.0f} million."
        )
    
    def summary_response(self):
        """Generate a financial health snapshot."""
        fy25 = self.data.get_all_companies_year(2025)
        
        lines = ["FY2025 Financial Health Snapshot:"]
        
        for _, row in fy25.iterrows():
            margin = row['Net_Margin_Pct']
            
            if margin > 30:
                emoji = "🟢"
                assessment = "Strong growth + profitability"
            elif margin > 15:
                emoji = "🟡"
                assessment = "Stable, watch leverage"
            else:
                emoji = "🔴"
                assessment = "Profitability crisis"
            
            lines.append(
                f"{emoji} {row['Company']}: "
                f"Revenue ${row['Total_Revenue']:,.0f}M | "
                f"Margin {margin:.1f}% | {assessment}"
            )
        
        return "\n".join(lines)
    
    def fallback_response(self):
        """Return help message for unrecognized queries."""
        from config import FALLBACK_MESSAGE
        return FALLBACK_MESSAGE