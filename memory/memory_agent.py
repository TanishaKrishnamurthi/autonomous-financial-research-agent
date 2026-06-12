import json

MEMORY_FILE = "memory/history.json"


def save_memory(query: str, report: str):

    try:
        with open(MEMORY_FILE, "r") as file:
            memory = json.load(file)

    except Exception:
        memory = []

    memory.append(
        {
            "query": query,
            "report": report
        }
    )

    with open(MEMORY_FILE, "w") as file:
        json.dump(
            memory,
            file,
            indent=4
        )


def get_memory():

    try:
        with open(MEMORY_FILE, "r") as file:
            memory = json.load(file)

    except Exception:
        memory = []

    return memory