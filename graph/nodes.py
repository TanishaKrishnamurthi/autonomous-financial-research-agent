# from agent.planner_agent import planner_agent
# from agent.executor_agent import executor_agent
# from agent.report_generator import generate_report
# from evaluation.evaluator_agent import evaluator_agent
# from agent.revision_agent import revision_agent


# def planner_node(state):
#     plan = planner_agent(state["query"])

#     return {
#         "plan": plan
#     }


# def report_node(state):
#     report = generate_report(
#         state["query"],
#         state["research_data"]
#     )

#     return {
#         "report": report
#     }


# def revision_node(state):

#     revised_query = revision_agent(
#         state["query"],
#         state["evaluation"]
#     )

#     return {
#         "revised_query": revised_query
#     }

# def executor_node(state):

#     query = state.get(
#         "revised_query",
#         state["query"]
#     )

#     research_data = executor_agent(query)

#     return {
#         "research_data": research_data
#     }

# def evaluator_node(state):

#     evaluation = evaluator_agent(
#         state["research_data"]
#     )

#     return {
#         "evaluation": evaluation
#     }

from agent.planner_agent import planner_agent
from agent.executor_agent import executor_agent
from agent.report_generator import generate_report
from evaluation.evaluator_agent import evaluator_agent
from agent.revision_agent import revision_agent
from agent.save_report_agent import save_report
from agent.company_symbol_agent import company_symbol_agent
from memory.memory_agent import save_memory
from memory.retrieve_memory_agent import retrieve_memory_agent
from agent.multi_company_symbol_agent import (
    multi_company_symbol_agent
)

from agent.multi_executor_agent import (
    multi_executor_agent
)

from agent.multi_report_generator import (
    multi_report_generator
)

def planner_node(state):
    plan = planner_agent(state["query"])

    return {
        "plan": plan
    }


def executor_node(state):

    research_data = executor_agent(
        state["symbol"]
    )

    return {
        "research_data": research_data
    }

def evaluator_node(state):

    evaluation = evaluator_agent(
        state["research_data"]
    )

    return {
        "evaluation": evaluation
    }


def revision_node(state):

    revised_query = revision_agent(
        state["query"],
        state["evaluation"]
    )

    retry_count = state.get(
        "retry_count",
        0
    ) + 1

    return {
        "revised_query": revised_query,
        "retry_count": retry_count
    }


def report_node(state):

    report = generate_report(

        state["symbol"],
        state["research_data"]
        
        )

    return {
        "report": report
    }

from agent.save_report_agent import save_report

def save_report_node(state):

    report = state["report"]
    symbol = state["symbol"]

    save_report(
        symbol,
        report
    )

    return {
        "report_path": f"results/{symbol}_report.md"
    }

from agent.multi_company_symbol_agent import (
    multi_company_symbol_agent
)

def symbol_node(state):

    symbol = company_symbol_agent(
        state["query"]
    )

    return {
        "symbol": symbol
    }

def save_memory_node(state):

    save_memory(
        state["symbol"],
        state["report"]
    )

    return {
        "memory_status": "saved"
    }

def retrieve_memory_node(state):

    result = retrieve_memory_agent(
        state["symbol"]
    )

    # print("Memory result:", result)

    return {
        "memory_found": result["found"],
        "report": result.get("report", "")
    }

def multi_symbol_node(state):

    symbols = multi_company_symbol_agent(
        state["query"]
    )

    return {
        "symbols": symbols
    }


def multi_executor_node(state):

    research_data = multi_executor_agent(
        state["symbols"]
    )

    return {
        "multi_research_data": research_data
    }

def multi_report_node(state):

    report = multi_report_generator(
        state["query"],
        state["multi_research_data"]
    )

    return {
        "report": report
    }