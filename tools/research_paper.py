import os
from dotenv import load_dotenv
from tavily import TavilyClient
from langchain_core.tools import tool


load_dotenv()


client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


@tool
def search_research_paper(topic: str):
    """
    Search latest research papers and academic articles about a topic.

    Args:
        topic: Research topic to search.

    Returns:
        List of research papers with title, URL, and content.
    """

    response = client.search(
        query=f"""
        You are an AI research assistant.

        Find the latest research papers related to "{topic}".


        Provide:
        - Paper title
        - Authors (if available)
        - Publication source
        - URL
        - Short summary
        """,
        search_depth="advanced",
        max_results=5,
    )

    return response["results"]


if __name__ == "__main__":

    papers = search_research_paper.invoke(
        "Large Language Models"
    )

    for paper in papers:
        print("Title:", paper["title"])
        print("URL:", paper["url"])
        print("Content:", paper.get("content", "")[:300])
        print("-" * 60)