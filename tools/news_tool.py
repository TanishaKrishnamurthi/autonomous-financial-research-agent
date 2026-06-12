# import os
# from tavily import TavilyClient


# def news_data(company_name: str) -> list:
#     """Fetches the latest 5 news articles for a specified company using the Tavily Search API.

#     Args:
#         company_name (str): The name of the company to search news for.

#     Returns:
#         list: A list of dictionaries, where each dictionary contains 'title',
#               'source', 'url', and 'published_date' for an article.
#               Returns an empty list or a list with an error dict if an issue occurs.
#     """
#     try:
#         # Retrieve the API key from environment variables
#         api_key = os.getenv("TAVILY_API_KEY")
#         if not api_key:
#             return [{"error": "TAVILY_API_KEY environment variable is not set."}]

#         # Initialize the Tavily client
#         tavily_client = TavilyClient(api_key=api_key)

#         # Execute search focusing on news topics, limiting to the latest 5 results
#         search_response = tavily_client.search(
#             query=f"{company_name} latest business financial news",
#             topic="news",
#             max_results=5,
#         )

#         # Extract the results list from the response
#         articles = search_response.get("results", [])

#         news_list = []
#         for article in articles:
#             # Process and safely extract the required fields
#             news_item = {
#                 "title": article.get("title", "No Title Available"),
#                 # Tavily doesn't always provide a separate 'source' field;
#                 # parsing the domain from the URL or using a fallback string is common practice.
#                 "source": (
#                     article.get("url", "").split("/")[2]
#                     if article.get("url")
#                     else "Unknown Source"
#                 ),
#                 "url": article.get("url", ""),
#                 "published_date": article.get("published_date", "Unknown Date"),
#             }
#             news_list.append(news_item)

#         return news_list

#     except Exception as e:
#         # Catch network, API, or formatting issues safely
#         return [{"error": f"An error occurred while fetching news: {str(e)}"}]
import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

def news_data(company_name):
    results_list = []

    try:
        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            return [{"error": "TAVILY_API_KEY not found"}]

        client = TavilyClient(api_key=api_key)

        response = client.search(
            query=f"{company_name} latest business financial news",
            search_depth="basic",
            topic="news",
            max_results=5
        )

        articles = response.get("results", [])

        for article in articles:
            news_item = {
                "title": article.get("title", "No title available"),
                "source": (
                    article.get("url", "").split("/")[2]
                    if article.get("url")
                    else "Unknown Source"
                ),
                "url": article.get("url", ""),
                "published_date": article.get("published_date", "Unknown date")
            }

            results_list.append(news_item)

    except Exception as e:
        return [{
            "error": f"Failed to fetch news for {company_name}: {str(e)}"
        }]

    return results_list