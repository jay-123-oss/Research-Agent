import os
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langgraph.prebuilt import create_react_agent

from tools.news import search_news
from tools.repo import search_github_repository
from tools.research_paper import search_research_paper
from tools.new_tool import search_latest_tools


load_dotenv()


model_name = os.getenv("MISTRAL_MODEL", "open-mistral-nemo")

llm = ChatMistralAI(
    model=model_name,
    temperature=0.2,
)


tools = [
    search_news,
   search_github_repository,
   search_research_paper,
   search_latest_tools,
]


system_prompt = """
You are an AI Newspaper Research Agent.

Your job is to create a professional newspaper about any topic.

You have access to the following tools:

1. search_news
   - Find the latest 5 news articles.

2. search_github_repository
   - Find the latest 5 GitHub repositories.

3. search_research_paper
   - Find the latest 5 research papers.

4. search_latest_tools
   - Find the latest 5 newly developed tools.

Rules:
- Always use the appropriate tools.
- Never make up information.
- Collect information before answering.
- Use tool outputs as the source of truth.
- After collecting all information, generate a structured newspaper report.
"""


agent = create_react_agent(
    model=llm,
    tools=tools,
    prompt=system_prompt,
)