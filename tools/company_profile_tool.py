import yfinance as yf


def company_profile(symbol):
    stock = yf.Ticker(symbol)

    info = stock.info

    profile = {
        "company_name": info.get("longName"),
        "sector": info.get("sector"),
        "industry": info.get("industry"),
        "country": info.get("country"),
        "market_cap": info.get("marketCap")
    }

    return profile