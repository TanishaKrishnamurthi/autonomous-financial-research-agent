from agent.multi_executor_agent import multi_executor_agent
from agent.multi_report_generator import (
    multi_report_generator
)

query = (
    "Compare Tesla and Amazon"
)

symbols = [
    "TSLA",
    "AMZN"
]

research_data = multi_executor_agent(
    symbols
)

report = multi_report_generator(
    query,
    research_data
)

print(report)