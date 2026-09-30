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
    Search latest developer tools, libraries, frameworks, and software tools related to a topic.

    Args:
        topic: Technology or topic name for searching latest tools and releases.

    Returns:
        List of latest 5 software tools, developer utilities, or libraries with title, URL, and summary.
    """

    response = client.search(
        query=f"""
        You are a technology research assistant.

        Find the latest and trending software tools, developer utilities, AI tools, libraries, or frameworks related to "{topic}".

        Requirements:
        - Prioritize newly launched or trending tools in the last 6 months.
        - Return top 5 tools or developer utilities.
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
