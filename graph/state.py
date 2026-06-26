# from typing import TypedDict

# from typing import TypedDict

# class AgentState(TypedDict):
#     query: str

#     symbol: str
#     symbols: list

#     plan: str

#     research_data: dict
#     combined_research_data: dict

#     evaluation: dict
#     revised_query: str
#     retry_count: int

#     report: str
#     report_path: str

#     memory_status: str

#     memory_found: bool

from typing import TypedDict

class AgentState(TypedDict):

    query: str

    symbol: str
    symbols: list

    plan: str

    research_data: dict
    multi_research_data: dict

    evaluation: dict

    report: str

    retry_count: int

    report_path: str

    memory_status: str

    memory_found: bool