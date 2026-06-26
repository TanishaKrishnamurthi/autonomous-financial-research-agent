import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)


# def company_symbol_agent(query: str) -> str:
#     """
#     Convert a user's natural language query
#     into a stock ticker symbol.
#     """

#     model = genai.GenerativeModel(
#         "gemini-flash-latest"
#     )
    
#     prompt = f"""
#     Extract the stock ticker symbol
#     from the following query.

#     Query:
#     {query}

#     Return only the ticker symbol.
#     Examples:

#     Tesla -> TSLA
#     Apple -> AAPL
#     Nvidia -> NVDA
#     Microsoft -> MSFT

#     Do not explain anything.
#     """

#     response = model.generate_content(
#         prompt
#     )

#     return response.text.strip()
def company_symbol_agent(query):

    query = query.lower()

    symbol_map = {
        "tesla": "TSLA",
        "apple": "AAPL",
        "microsoft": "MSFT",
        "nvidia": "NVDA",
        "amazon": "AMZN",
        "google": "GOOGL"
    }

    for company, symbol in symbol_map.items():
        if company in query:
            return symbol

    return query.upper()