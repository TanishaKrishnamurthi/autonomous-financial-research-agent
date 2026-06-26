from agent.multi_executor_agent import multi_executor_agent
from evaluation.evaluator_agent import evaluator_agent

symbols = [
    "TSLA",
    "AMZN"
]

research_data = multi_executor_agent(
    symbols
)

result = evaluator_agent(
    research_data
)

print(result)