import yfinance as yf


def financial_data(symbol):
    result = {
        "symbol": symbol.upper(),
        "revenue": None,
        "net_income": None,
        "total_assets": None,
        "total_liabilities": None,
        "error": None
    }

    try:
        ticker = yf.Ticker(symbol)

        income_stmt = ticker.financials
        balance_sheet = ticker.balance_sheet

        if income_stmt.empty or balance_sheet.empty:
            result["error"] = f"No financial data found for {symbol}"
            return result

        if "Total Revenue" in income_stmt.index:
            result["revenue"] = float(
                income_stmt.loc["Total Revenue"].iloc[0]
            )

        if "Net Income" in income_stmt.index:
            result["net_income"] = float(
                income_stmt.loc["Net Income"].iloc[0]
            )

        if "Total Assets" in balance_sheet.index:
            result["total_assets"] = float(
                balance_sheet.loc["Total Assets"].iloc[0]
            )

        if "Total Liabilities Net Minority Interest" in balance_sheet.index:
            result["total_liabilities"] = float(
                balance_sheet.loc[
                    "Total Liabilities Net Minority Interest"
                ].iloc[0]
            )

        elif "Total Liab" in balance_sheet.index:
            result["total_liabilities"] = float(
                balance_sheet.loc["Total Liab"].iloc[0]
            )

    except Exception as e:
        result["error"] = str(e)

    return result