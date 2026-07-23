import os
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.tools import tool


load_dotenv()


client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_github_repository(topic: str):
    """
    Search GitHub repositories related to a given topic.

    Args:
        topic: Technology or project topic to search on GitHub.

    Returns:
        List of GitHub repositories with title, URL, and description.
    """

    response = client.search(
        query=f"""
        You are a GitHub repository research assistant.

        Find the best GitHub repositories related to "{topic}".

        Requirements:
        - Prefer popular and actively maintained repositories.
        - Return top 5 repositories.
        """,
        search_depth="advanced",
        max_results=5,
    )

    return response["results"]


if __name__ == "__main__":

    repos = search_github_repository.invoke(
        "LangGraph AI Agent"
    )

    for repo in repos:
        print("Title:", repo["title"])
        print("URL:", repo["url"])
        print("Content:", repo.get("content", "")[:300])
        print("-" * 60)