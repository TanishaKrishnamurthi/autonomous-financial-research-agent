from memory.memory_agent import get_memory


def retrieve_memory_agent(symbol: str):

    history = get_memory()

    for item in history:

        if item.get("symbol") == symbol:

            return {
                "found": True,
                "report": item["report"]
            }

    return {
        "found": False
    }