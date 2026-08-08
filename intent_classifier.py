# intent_classifier.py
"""Determines user intent from natural language queries."""

import re


class IntentClassifier:
    def __init__(self):
        self.companies = ["microsoft", "apple", "tesla"]
        
        self.intent_patterns = {
            'revenue': [
                r'revenue', r'sales', r'top.line', r'turnover',
                r'how much did .* make', r'how much money'
            ],
            'income': [
                r'net income', r'profit', r'earnings',
                r'bottom line', r'net profit', r'how much did .* earn'
            ],
            'margin': [
                r'margin', r'profitability', r'efficiency',
                r'profit margin', r'net margin'
            ],
            'most_profitable': [
                r'most profitable', r'highest net income',
                r'made the most money', r'best performing'
            ],
            'summary': [
                r'summary', r'health', r'overview',
                r'snapshot', r'compare all', r'overall'
            ]
        }
    
    def extract_company(self, query):
        """Find which company the user is asking about."""
        query_lower = query.lower()
        for company in self.companies:
            if company in query_lower:
                return company.title()
        return None
    
    def classify(self, query):
        """
        Classify user query into an intent.
        Returns: (intent_name, company_name or None)
        """
        query_lower = query.lower()
        company = self.extract_company(query)
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query_lower):
                    return intent, company
        
        return 'unknown', company