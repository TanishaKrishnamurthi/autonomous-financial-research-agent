from tools.company_profile_tool import company_profile
from tools.financial_data_tool import financial_data
from tools.news_tool import news_data
from tools.sec_edgar_tool import sec_filing_data


TOOLS = {
    "company_profile": company_profile,
    "financial_data": financial_data,
    "news_data": news_data,
    "sec_filing_data": sec_filing_data
}