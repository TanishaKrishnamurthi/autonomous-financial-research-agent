import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def multi_report_generator(
    query: str,
    research_data: dict
):

    prompt = f"""
You are a professional financial analyst.

User Query:

{query}

Research Data:

{research_data}

Instructions:

- Answer the user's question.
- Compare all companies involved.
- Compare revenues, profits, assets, liabilities, opportunities and risks.
- Mention which company performs better whenever possible.
- Produce a professional comparison report.
"""

    response = model.generate_content(
        prompt
    )

    return response.text