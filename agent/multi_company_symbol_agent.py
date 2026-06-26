from agent.company_symbol_agent import company_symbol_agent


def multi_company_symbol_agent(query):

    companies = []

    separators = [
        ",",
        " and ",
        " vs ",
        " versus "
    ]

    temp_query = query.lower()

    for separator in separators:

        temp_query = temp_query.replace(
            separator,
            "|"
        )

    company_names = temp_query.split("|")

    for company in company_names:

        company = company.strip()

        if company:

            symbol = company_symbol_agent(company)

            companies.append(symbol)

    return list(
        set(companies)
    )