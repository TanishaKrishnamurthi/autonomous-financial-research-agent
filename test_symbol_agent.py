from agent.company_symbol_agent import company_symbol_agent

query = "Analyze Tesla stock"

symbol = company_symbol_agent(query)

print(symbol)