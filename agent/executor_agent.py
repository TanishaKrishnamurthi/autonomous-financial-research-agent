from tools.company_profile_tool import company_profile
from tools.financial_data_tool import financial_data
from tools.news_tool import news_data
from tools.sec_edgar_tool import sec_filing_data


def executor_agent(symbol: str) -> dict:
    """
    Execute all research tools and collect results.
    """

    results = {}

    # Company Profile
    results["company_profile"] = company_profile(symbol)

    # Financial Data
    results["financial_data"] = financial_data(symbol)

    # Latest News
    results["news_data"] = news_data(symbol)

    # SEC Filings
    results["sec_filing_data"] = sec_filing_data(symbol)

    return results