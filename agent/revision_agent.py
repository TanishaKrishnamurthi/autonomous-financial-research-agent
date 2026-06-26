# def revision_agent(
#     query: str,
#     evaluation: dict
# ) -> str:
#     """
#     Revise the query based on evaluation results.
#     """

#     reason = evaluation["reason"]

#     revised_query = (
#         f"{query}. "
#         f"Please retry because previous attempt failed: {reason}"
#     )

#     return revised_query

def revision_agent(
    query: str,
    evaluation: dict
) -> str:
    """
    Revise the query based on evaluation results.
    """

    reason = evaluation["reason"]

    if reason == "Financial data missing.":
        return query

    if reason == "News data missing.":
        return query

    if reason == "SEC filing data missing.":
        return query

    return query