# config.py
"""Configuration settings for the GFC Financial Chatbot."""

# Data settings
DATA_PATH = "data/Finance.csv"
COMPANIES = ["Microsoft", "Apple", "Tesla"]
FISCAL_YEARS = [2023, 2024, 2025]

# Chatbot settings
FALLBACK_MESSAGE = (
    "Sorry, I didn't understand that. I can answer questions about:\n"
    "  • Total revenue of Microsoft, Apple, or Tesla\n"
    "  • Net income of Microsoft, Apple, or Tesla\n"
    "  • Net margin comparison across all three\n"
    "  • Which company is most profitable\n"
    "  • Financial health summary"
)

# Intent keywords
REVENUE_KEYWORDS = ["revenue", "sales", "top line", "turnover"]
INCOME_KEYWORDS = ["net income", "profit", "earnings", "bottom line"]
MARGIN_KEYWORDS = ["margin", "profitability", "efficiency"]
SUMMARY_KEYWORDS = ["summary", "health", "overview", "snapshot"]