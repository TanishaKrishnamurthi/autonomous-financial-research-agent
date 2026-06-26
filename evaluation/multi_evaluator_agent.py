def multi_evaluator_agent(research_data: dict):

    for symbol, data in research_data.items():

        if data["company_profile"].get("error"):
            return {
                "status": "FAIL",
                "reason": f"{symbol} company profile missing."
            }

        if data["financial_data"].get("error"):
            return {
                "status": "FAIL",
                "reason": f"{symbol} financial data missing."
            }

        if len(data["news_data"]) == 0:
            return {
                "status": "FAIL",
                "reason": f"{symbol} news missing."
            }

        if data["sec_filing_data"].get("error"):
            return {
                "status": "FAIL",
                "reason": f"{symbol} SEC filing missing."
            }

    return {
        "status": "PASS",
        "reason": "All tools executed successfully."
    }