# main.py
"""Entry point to run the GFC Financial Chatbot."""

from chatbot import FinancialChatbot


def main():
    bot = FinancialChatbot()
    
    print("=" * 50)
    print("🤖 GFC FINANCIAL CHATBOT")
    print("=" * 50)
    print("Type your question below (or 'exit' to quit):\n")
    
    while True:
        user_input = input("You: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("\nChatbot: Thank you for using GFC Financial Chatbot. Goodbye!")
            break
        
        if not user_input:
            continue
        
        response = bot.chat(user_input)
        print(f"Chatbot: {response}\n")


if __name__ == "__main__":
    main()