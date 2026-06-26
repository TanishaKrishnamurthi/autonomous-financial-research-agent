# import os
# from dotenv import load_dotenv
# import google.generativeai as genai

# # Load environment variables
# load_dotenv()

# # Get API key
# api_key = os.getenv("GEMINI_API_KEY")

# # Configure Gemini
# from tools.company_profile_tool import company_profile

# profile = company_profile("TSLA")

# print(profile)

# # Create model
# model = genai.GenerativeModel("gemini-2.5-flash")

# # User query
# query = "Analyze Tesla"

# # Generate response
# response = model.generate_content(query)

# # Print response
# print(response.text)



# from tools.company_profile_tool import company_profile

# profile = company_profile("TSLA")

# print(profile)


# from tools.financial_data_tool import financial_data

# data = financial_data("TSLA")

# print(data)

# from tools.company_profile_tool import company_profile
# from tools.financial_data_tool import financial_data

# print(company_profile("TSLA"))
# print()
# print(financial_data("TSLA"))

# from tools.news_tool import news_data

# news = news_data("Tesla")

# for article in news:
#     print(article)
#     print()

# from tools.sec_edgar_tool import sec_filing_data

# print(sec_filing_data("TSLA"))

# from tools.sec_edgar_tool import sec_filing_data

# data = sec_filing_data("TSLA")

# print(data)

# from tools.tool_registry import TOOLS

# print(TOOLS.keys())

# from agent.planner_agent import planner_agent

# plan = planner_agent(
#     "Analyze Tesla stock"
# )

# print(plan)

# from agent.executor_agent import executor_agent

# research_data = executor_agent("TSLA")

# print(research_data)

# from agent.executor_agent import executor_agent
# from agent.report_generator import generate_report

# query = "Analyze Tesla stock"

# research_data = executor_agent("TSLA")

# report = generate_report(
#     query,
#     research_data
# )

# print(report)
# from agent.executor_agent import executor_agent
# from agent.report_generator import generate_report
# from memory.memory_agent import (
    # save_memory,
#     get_memory
# )

# query = "Analyze Tesla stock"

# research_data = executor_agent("TSLA")

# report = generate_report(
#     query,
#     research_data
# )

# save_memory(
#     query,
#     report
# )

# print(get_memory())
from graph.graph_builder import graph

initial_state = {
    "query": "Give me Microsoft financial analysis",
    "retry_count": 0
}

result = graph.invoke(initial_state)

print(result["report"])