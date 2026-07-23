import os
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.tools import tool


load_dotenv()


client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_news(topic: str):
    """
    Search latest news articles about a given topic.

    Args:
        topic: The topic for which latest news needs to be searched.

    Returns:
        A list of latest news articles with title, URL, and content.
    """

    response = client.search(
        query=f"""
        You are an AI news research assistant.

        Find the latest 5 news articles related to "{topic}".

        Requirements:
        - Prioritize news published within the last 30 days.
        - Return exactly 5 news articles.
        """,
        search_depth="advanced",
        max_results=5,
    )

    return response["results"]


if __name__ == "__main__":

    news = search_news.invoke("LangGraph")

    for article in news:
        print(article["title"])
        print(article["url"])
        print("-----")