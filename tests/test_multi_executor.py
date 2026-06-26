from agent.multi_executor_agent import (
    multi_executor_agent
)

symbols = [
    "TSLA",
    "AMZN"
]

result = multi_executor_agent(
    symbols
)

print(result.keys())