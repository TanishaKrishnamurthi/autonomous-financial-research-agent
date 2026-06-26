# import json

# MEMORY_FILE = "memory/history.json"


# def save_memory(query: str, report: str):

#     try:
#         with open(MEMORY_FILE, "r") as file:
#             memory = json.load(file)

#     except Exception:
#         memory = []

#     memory.append(
#         {
#             "query": query,
#             "report": report
#         }
#     )

#     with open(MEMORY_FILE, "w") as file:
#         json.dump(
#             memory,
#             file,
#             indent=4
#         )


# def get_memory():

#     try:
#         with open(MEMORY_FILE, "r") as file:
#             memory = json.load(file)

#     except Exception:
#         memory = []

#     return memory

import json
import os


HISTORY_FILE = "memory/history.json"


def save_memory(symbol: str, report: str):

    if os.path.exists(HISTORY_FILE):

        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            history = json.load(file)

    else:

        history = []


    history.append(
        {
            "symbol": symbol,
            "report": report
        }
    )


    with open(
        HISTORY_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def get_memory():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(
        HISTORY_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        history = json.load(file)

    return history