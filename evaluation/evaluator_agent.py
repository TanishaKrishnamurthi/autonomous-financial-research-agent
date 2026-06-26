def evaluator_agent(research_data: dict):

    if research_data["company_profile"].get("error"):
        return {
            "status": "FAIL",
            "reason": "Company profile data missing."
        }

    if research_data["financial_data"].get("error"):
        return {
            "status": "FAIL",
            "reason": "Financial data missing."
        }

    if len(research_data["news_data"]) == 0:
        return {
            "status": "FAIL",
            "reason": "News data missing."
        }

    if research_data["sec_filing_data"].get("error"):
        return {
            "status": "FAIL",
            "reason": "SEC filing data missing."
        }

    return {
        "status": "PASS",
        "reason": "All tools executed successfully."
    }