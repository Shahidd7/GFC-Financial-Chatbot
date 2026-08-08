# test_chatbot.py
"""Unit tests for the chatbot."""

import unittest
from chatbot import FinancialChatbot


class TestFinancialChatbot(unittest.TestCase):
    
    @classmethod
    def setUpClass(cls):
        cls.bot = FinancialChatbot()
    
    def test_revenue_microsoft(self):
        response = self.bot.chat("What is Microsoft's revenue?")
        self.assertIn("281724", response)
        self.assertIn("Microsoft", response)
    
    def test_income_tesla(self):
        response = self.bot.chat("What is Tesla's net income?")
        self.assertIn("3794", response)
        self.assertIn("decrease", response)
    
    def test_margin_comparison(self):
        response = self.bot.chat("What are the net margins?")
        self.assertIn("Microsoft", response)
        self.assertIn("Apple", response)
        self.assertIn("Tesla", response)
    
    def test_most_profitable(self):
        response = self.bot.chat("Which company is most profitable?")
        self.assertIn("Apple", response)
    
    def test_summary(self):
        response = self.bot.chat("Give me a summary")
        self.assertIn("Snapshot", response)
    
    def test_unknown_query(self):
        response = self.bot.chat("What's the weather?")
        self.assertIn("Sorry", response)
    
    def test_context_memory(self):
        # Ask about Apple
        self.bot.chat("What is Apple's revenue?")
        # Follow-up without mentioning Apple
        response = self.bot.chat("What about its profit?")
        self.assertIn("Apple", response)


if __name__ == '__main__':
    unittest.main()