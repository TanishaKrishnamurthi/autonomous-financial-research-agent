from agent.executor_agent import executor_agent


def multi_executor_agent(symbols):

    all_research_data = {}

    for symbol in symbols:

        research_data = executor_agent(symbol)

        all_research_data[symbol] = research_data

    return all_research_data