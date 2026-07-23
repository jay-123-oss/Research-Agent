import os
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.tools import tool


load_dotenv()

client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_latest_tools(topic: str):
    """
    Search latest news articles related to a topic.

    Args:
        topic: Topic name for searching latest news.

    Returns:
        Latest 5 news articles.
    """

    response = client.search(
        query=f"""
        You are an AI news research assistant.

        Find the latest 5 news articles related to "{topic}".

        Requirements:
        - Prioritize news published within the last 30 days. 
        """,
        search_depth="advanced",
        max_results=5,
    )

    return response["results"]


if __name__ == "__main__":

    results = search_latest_tools.invoke("LangGraph")

    for item in results:
        print(item["title"])
        print(item["url"])
        print("-----")
