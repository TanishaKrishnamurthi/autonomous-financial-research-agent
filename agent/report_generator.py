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


def generate_report(query: str, research_data: dict) -> str:
    """
    Generate a professional financial research report.
    """

    prompt = f"""
You are a professional financial analyst.

User query:
{query}

Research data:
{research_data}

Write a structured investment research report.

Include:

1. Company Overview
2. Financial Performance
3. Latest News
4. SEC Filings Insights
5. Risks
6. Opportunities
7. Conclusion

Use professional language.
"""

    response = model.generate_content(prompt)

    return response.text