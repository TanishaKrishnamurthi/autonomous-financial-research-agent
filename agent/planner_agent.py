import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-flash-latest"
)


def planner_agent(query: str) -> str:
    """
    Creates a research plan.
    """

    prompt = f"""
You are a financial research planner.

Given a user query:

{query}

Create a step-by-step research plan.

Available tools:

1. company_profile
2. financial_data
3. news_data
4. sec_filing_data

Return only numbered steps.
"""

    response = model.generate_content(prompt)

    return response.text