# GFC Financial Chatbot

AI-powered chatbot that analyzes 10-K financial data for Microsoft, Tesla, and Apple.

## How to Run

1. Install dependencies:
pip install -r requirement.txt

2. Run the chatbot:
python main.py

3. Type a query, e.g.:
   - "What is Microsoft's revenue?"
   - "What is Tesla's net income?"
   - "What are the net margins?"
   - "Which company is most profitable?"
   - "Give me a summary"

4. Type `exit` to quit.

## Project Structure

- `main.py` — Entry point
- `chatbot.py` — Core chatbot logic
- `data_loader.py` — Data processing
- `intent_classifier.py` — Query understanding
- `response_generator.py` — Natural language responses
- `config.py` — Settings
- `test_chatbot.py` — Unit tests
- `data/Finance.csv` — Financial data

## Data Source

SEC EDGAR 10-K filings (FY2023–FY2025), cross-verified with Yahoo Finance.