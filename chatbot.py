# chatbot.py
"""Main chatbot class that ties everything together."""

from data_loader import DataLoader
from intent_classifier import IntentClassifier
from response_generator import ResponseGenerator
from config import DATA_PATH


class FinancialChatbot:
    def __init__(self):
        print("🔄 Loading financial data...")
        self.data = DataLoader(DATA_PATH)
        self.classifier = IntentClassifier()
        self.responder = ResponseGenerator(self.data)
        self.last_company = None
        print("✅ Chatbot ready!\n")
    
    def chat(self, user_input):
        """
        Process a single user query and return a response.
        Also handles context (remembers last company mentioned).
        """
        intent, company = self.classifier.classify(user_input)
        
        # Context handling: if no company mentioned, use last one
        if not company and self.last_company:
            company = self.last_company
        
        # Remember this company for next turn
        if company:
            self.last_company = company
        
        # Route to appropriate response
        if intent == 'revenue':
            return self.responder.revenue_response(company)
        
        elif intent == 'income':
            return self.responder.income_response(company)
        
        elif intent == 'margin':
            return self.responder.margin_response()
        
        elif intent == 'most_profitable':
            return self.responder.most_profitable_response()
        
        elif intent == 'summary':
            return self.responder.summary_response()
        
        else:
            return self.responder.fallback_response()