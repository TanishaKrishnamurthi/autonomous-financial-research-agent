import os
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from sec_edgar_downloader import Downloader

load_dotenv()


def sec_filing_data(symbol: str) -> dict:
    """
    Fetch latest 10-K and 10-Q filing dates and URLs.

    Args:
        symbol (str): Stock ticker symbol.

    Returns:
        dict
    """

    result = {
        "symbol": symbol.upper(),
        "latest_10k_date": None,
        "latest_10k_url": None,
        "latest_10q_date": None,
        "latest_10q_url": None
    }

    if not symbol or not isinstance(symbol, str):
        result["error"] = (
            "Invalid input: symbol must be a non-empty string."
        )
        return result

    symbol = symbol.strip().upper()

    user_name = os.getenv(
        "SEC_USER_NAME",
        "Autonomous Financial Research Agent"
    )

    user_email = os.getenv(
        "SEC_USER_EMAIL"
    )

    try:
        dl = Downloader(
            company_name=user_name,
            email_address=user_email
        )

        # Download latest filings
        dl.get(
            "10-K",
            symbol,
            limit=1,
            download_details=False
        )

        dl.get(
            "10-Q",
            symbol,
            limit=1,
            download_details=False
        )

        base_path = (
            Path("sec-edgar-filings")
            / symbol
        )

        # ---------- 10-K ----------
        ten_k_path = base_path / "10-K"

        if ten_k_path.exists():

            folders = [
                f for f in ten_k_path.iterdir()
                if f.is_dir()
            ]

            if folders:

                latest_folder = max(
                    folders,
                    key=os.path.getmtime
                )

                accession = latest_folder.name

                accession_clean = accession.replace(
                    "-",
                    ""
                )

                result["latest_10k_url"] = (
                    f"https://www.sec.gov/Archives/"
                    f"edgar/data/{symbol}/"
                    f"{accession_clean}/"
                    f"{accession}.txt"
                )

        # ---------- 10-Q ----------
        ten_q_path = base_path / "10-Q"

        if ten_q_path.exists():

            folders = [
                f for f in ten_q_path.iterdir()
                if f.is_dir()
            ]

            if folders:

                latest_folder = max(
                    folders,
                    key=os.path.getmtime
                )

                accession = latest_folder.name

                accession_clean = accession.replace(
                    "-",
                    ""
                )

                result["latest_10q_url"] = (
                    f"https://www.sec.gov/Archives/"
                    f"edgar/data/{symbol}/"
                    f"{accession_clean}/"
                    f"{accession}.txt"
                )

    except Exception as e:

        result["error"] = (
            f"Failed to fetch SEC filings for "
            f"{symbol}: {str(e)}"
        )

    return result