from agent.multi_company_symbol_agent import (
    multi_company_symbol_agent
)

query = (
    "Tesla, Google, Nvidia and Microsoft"
)

symbols = multi_company_symbol_agent(
    query
)

print(symbols)