<!-- ========================================================= -->
<!--                       HERO SECTION                        -->
<!-- ========================================================= -->

<div align="center">

# 🔬 Research Agent

### AI-Powered Research Automation using LangGraph + LangChain + Tavily

<p align="center">
  <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&size=24&pause=1000&color=0A84FF&center=true&vCenter=true&width=700&lines=AI+Research+Automation;LangGraph+Powered+Agent;Repository+Search;Latest+News+Search;Research+Paper+Search;New+Developer+Tools+Search" />
</p>

<p align="center">

<img src="https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python"/>

<img src="https://img.shields.io/badge/LangGraph-Agent-orange?style=for-the-badge"/>

<img src="https://img.shields.io/badge/LangChain-Framework-green?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Tavily-Powered-purple?style=for-the-badge"/>

<img src="https://img.shields.io/badge/Open%20Source-❤-red?style=for-the-badge"/>

</p>

<p align="center">

<a href="https://github.com/YOUR_USERNAME/YOUR_REPOSITORY/stargazers">
<img src="https://img.shields.io/github/stars/YOUR_USERNAME/YOUR_REPOSITORY?style=social"/>
</a>

<a href="https://github.com/YOUR_USERNAME/YOUR_REPOSITORY/network/members">
<img src="https://img.shields.io/github/forks/YOUR_USERNAME/YOUR_REPOSITORY?style=social"/>
</a>

<a href="https://github.com/YOUR_USERNAME/YOUR_REPOSITORY/issues">
<img src="https://img.shields.io/github/issues/YOUR_USERNAME/YOUR_REPOSITORY"/>
</a>

<a href="https://github.com/YOUR_USERNAME/YOUR_REPOSITORY/blob/main/LICENSE">
<img src="https://img.shields.io/github/license/YOUR_USERNAME/YOUR_REPOSITORY"/>
</a>

</p>

</div>

---

# 🌟 Overview

**Research Agent** is an AI-powered research automation system built using **LangGraph**, **LangChain**, and the **Tavily Search API**.

Instead of manually searching multiple websites, the agent intelligently understands the user's query, selects the appropriate search tool, retrieves relevant information, and returns a structured response.

Whether you're searching for:

- 📦 Open-source repositories
- 📰 Latest technology news
- 🛠 Newly released developer tools
- 📄 Research papers

Research Agent performs all these tasks through a single AI-powered interface.

---

# 🎯 Project Objective

The primary goal of this project is to automate technical and academic research.

Instead of switching between multiple platforms, users simply ask a question in natural language, and the AI agent performs the research automatically.

This project demonstrates:

- Agentic AI
- Tool Calling
- LangGraph Workflows
- AI-powered Search Automation
- Modular Multi-Tool Architecture

---

# ✨ Features

## 🤖 AI Agent

- Intelligent query understanding
- Automatic tool selection
- Multi-domain research
- Structured responses

---

## 🔎 Search Capabilities

### 📦 Repository Search

Search repositories related to any topic.

Example

> Find LangGraph GitHub repositories.

---

### 📰 Latest News Search

Retrieve the latest news based on a topic.

Example

> Latest AI News.

---

### 🛠 New Developer Tool Search

Discover newly released frameworks, libraries, SDKs and AI tools.

Example

> New Python AI tools.

---

### 📄 Research Paper Search

Search research papers and technical publications.

Example

> Research papers on Agentic AI.

---

# ⚡ Why Research Agent?

Traditional Research

❌ Multiple websites

❌ Manual searching

❌ Time consuming

❌ Different interfaces

❌ Unorganized information

---

Research Agent

✅ Single interface

✅ AI powered

✅ Intelligent routing

✅ Fast research

✅ Organized responses

✅ Easy to extend

---

# 🚀 Built With

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| LangGraph | Agent Workflow |
| LangChain | AI Framework |
| Tavily Search API | Intelligent Search |
| Pydantic | Data Validation |
| FastAPI *(Optional)* | API Backend |

---

# 📷 Project Preview

> Replace these images with your own screenshots after completing the UI.

<p align="center">

<img width="900" src="images/home.png">

</p>

---

<p align="center">

<img width="900" src="images/chat.png">

</p>

---

<p align="center">

<img width="900" src="images/output.png">

</p>

---

# 📑 Table of Contents

- Overview
- Features
- Installation
- Project Structure
- Environment Variables
- How to Run
- How It Works
- Agent Workflow
- Available Tools
- Example Queries
- Future Improvements
- Contributing
- License
- Author

---

# ⭐ Star the Repository

If you like this project, please consider giving it a ⭐ on GitHub.

It motivates further development and helps others discover the project.

---

<!-- ========================================================= -->
<!--                 INSTALLATION & SETUP                      -->
<!-- ========================================================= -->

# 📂 Project Structure

```text
Research-Agent/
│
├── agent/
│   └── research_agent.py          # Main LangGraph Agent
│
├── tools/
│   ├── repository_search.py       # Repository Search Tool
│   ├── latest_news.py             # Latest News Tool
│   ├── research_paper.py          # Research Paper Tool
│   └── new_tools.py               # New Developer Tools Search
│
├── prompts/
│   └── system_prompt.py
│
├── config/
│   └── settings.py
│
├── main.py                        # Entry Point
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

# ⚙️ Requirements

Before running the project, make sure you have:

- Python **3.11+**
- pip
- Git
- Tavily API Key

---

# 📥 Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Research-Agent.git
```

Move into the project directory.

```bash
cd Research-Agent
```

---

# 🐍 Create Virtual Environment

## Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

---

## Linux / macOS

```bash
python3 -m venv venv
```

Activate

```bash
source venv/bin/activate
```

---

# 📦 Install Dependencies

Upgrade pip

```bash
python -m pip install --upgrade pip
```

Install required packages

```bash
pip install -r requirements.txt
```

---

# 📄 requirements.txt

Example dependencies:

```txt
langgraph
langchain
langchain-core
langchain-community
langchain-tavily
tavily-python

python-dotenv

pydantic

fastapi
uvicorn
```

> The actual dependencies may vary depending on your implementation.

---

# 🔑 Environment Variables

Create a file named

```
.env
```

Add your Tavily API Key.

```env
TAVILY_API_KEY=your_api_key_here
```

Never commit your `.env` file to GitHub.

---

# 🔐 .gitignore

```gitignore
__pycache__/
*.pyc

.env

venv/
.venv/

.vscode/
.idea/

*.log
```

---

# ▶️ Running the Project

Run the application.

```bash
python main.py
```

If your project exposes a FastAPI server.

```bash
uvicorn main:app --reload
```

Default server

```
http://127.0.0.1:8000
```

---

# 💻 Example Terminal

```text
(.venv)

Research Agent Started...

Loading LangGraph...

Loading Search Tools...

✓ Repository Search Ready

✓ Latest News Ready

✓ Research Paper Search Ready

✓ New Tool Search Ready

Agent Ready 🚀
```

---

# 🧪 Example Query

```text
Find the latest research papers on LangGraph.
```

---

```text
Latest AI news about OpenAI.
```

---

```text
Best repositories for Agentic AI.
```

---

```text
New developer tools for Python AI.
```

---

# 📌 API Key

This project uses the **Tavily Search API** for intelligent web search.

Steps:

1. Create an account on Tavily.
2. Generate an API key.
3. Add the key to your `.env` file.
4. Restart the application.

---

# 🚀 Installation Summary

```text
Clone Repository
        │
        ▼
Create Virtual Environment
        │
        ▼
Install Dependencies
        │
        ▼
Create .env
        │
        ▼
Add Tavily API Key
        │
        ▼
Run main.py
        │
        ▼
Research Agent Ready 🚀
```

---

# ❗ Common Errors

## ModuleNotFoundError

Install dependencies again.

```bash
pip install -r requirements.txt
```

---

## Missing Tavily API Key

Ensure your `.env` contains:

```env
TAVILY_API_KEY=your_api_key_here
```

---

## Virtual Environment Not Activated

Windows

```bash
venv\Scripts\activate
```

Linux

```bash
source venv/bin/activate
```

---

# ✅ Verification Checklist

- Python installed
- Virtual environment activated
- Dependencies installed
- Tavily API key configured
- Project starts successfully
- All four search tools load correctly

<!-- ========================================================= -->
<!--                    HOW RESEARCH AGENT WORKS               -->
<!-- ========================================================= -->

# 🧠 How Research Agent Works

The **Research Agent** is built using **LangGraph** and follows an intelligent
tool-routing workflow.

Instead of calling every search tool for every request, the agent first
understands the user's intent and then selects the most appropriate search
tool.

This makes the system:

- Faster
- More efficient
- Easier to extend
- Easier to maintain

---

# 🔄 Workflow

```
                 User Query
                      │
                      ▼
            Research Agent (LangGraph)
                      │
                      ▼
             Analyze User Intent
                      │
      ┌───────────────┼───────────────┐
      │               │               │
      ▼               ▼               ▼
 Repository      Latest News      New Tools
      │                               │
      └───────────────┬───────────────┘
                      ▼
              Research Papers
                      │
                      ▼
             Tavily Search API
                      │
                      ▼
           Collect Search Results
                      │
                      ▼
           Generate Final Response
                      │
                      ▼
                  User
```

---

# 🏗️ System Architecture

```mermaid
flowchart TD

A[User]

B[Research Agent]

C[Intent Analysis]

D[Repository Search]

E[Latest News Search]

F[New Tool Search]

G[Research Paper Search]

H[Tavily Search API]

I[Search Results]

J[Final AI Response]

A --> B

B --> C

C --> D
C --> E
C --> F
C --> G

D --> H
E --> H
F --> H
G --> H

H --> I

I --> J
```

---

# 🎯 Tool Selection Logic

The agent first determines **what the user actually wants**.

Example:

User:

> Latest AI news

Selected Tool:

```
Latest News Search
```

---

User:

> Best LangGraph repositories

Selected Tool:

```
Repository Search
```

---

User:

> Research papers on Agentic AI

Selected Tool:

```
Research Paper Search
```

---

User:

> New AI coding frameworks

Selected Tool:

```
New Tool Search
```

---

This intelligent routing avoids unnecessary API calls and improves response
quality.

---

# 🛠 Available Search Tools

## 📦 Repository Search

Purpose

Searches for repositories related to a specific topic.

Examples

- LangGraph
- LangChain
- FastAPI
- MCP Servers
- Agent Frameworks

Typical Query

```
Find LangGraph repositories.
```

---

## 📰 Latest News Search

Purpose

Retrieves the latest news from the web.

Examples

- OpenAI
- Google
- Anthropic
- AI
- Python

Typical Query

```
Latest OpenAI news.
```

---

## 🛠 New Developer Tool Search

Purpose

Finds recently launched developer tools.

Examples

- AI IDEs
- Frameworks
- SDKs
- APIs
- Libraries

Typical Query

```
New AI developer tools.
```

---

## 📄 Research Paper Search

Purpose

Searches academic publications and technical papers.

Examples

- RAG
- LangGraph
- Agentic AI
- LLM
- Transformers

Typical Query

```
Research papers on LangGraph.
```

---

# 🌐 Tavily Search API

All four search tools are powered by the **Tavily Search API**.

Instead of using separate APIs for:

- GitHub
- News
- Research Papers
- Developer Tools

each tool sends a specialized search query to Tavily, which retrieves relevant,
up-to-date information from the web.

This provides a unified and flexible search experience while keeping the agent
architecture simple.

---

# ⚡ Request Lifecycle

```
User asks a question
        │
        ▼
Research Agent receives request
        │
        ▼
Intent Analysis
        │
        ▼
Select Appropriate Tool
        │
        ▼
Generate Search Query
        │
        ▼
Call Tavily API
        │
        ▼
Receive Search Results
        │
        ▼
Format Response
        │
        ▼
Return Final Answer
```

---

# 💬 Example Conversation

### User

```
Find the latest research papers on Agentic AI.
```

↓

Agent selects

```
Research Paper Search
```

↓

Tavily Search API

↓

Search Results

↓

Formatted Response

↓

Returned to User

---

### User

```
Latest news about Google Gemini.
```

↓

Agent selects

```
Latest News Search
```

↓

Tavily Search API

↓

News Results

↓

Final Response

---

### User

```
Find the best repositories for MCP.
```

↓

Agent selects

```
Repository Search
```

↓

Tavily Search API

↓

Repository Results

↓

Final Response

---

# 🚀 Why LangGraph?

LangGraph provides a powerful framework for building stateful AI agents.

Benefits include:

- Intelligent workflow management
- Easy tool integration
- Scalable architecture
- State management
- Modular design
- Future multi-agent support
- Easy debugging
- Flexible routing logic

---

# 💡 Why Tavily?

Instead of integrating multiple APIs individually, Tavily acts as a unified
AI search engine that simplifies development.

Advantages:

- Real-time web search
- High-quality search results
- AI-optimized responses
- Easy integration
- Reliable performance
- Reduced development complexity
- Supports multiple research domains

---

# 🎯 Key Highlights

- 🤖 AI-powered research assistant
- 🔄 Intelligent tool routing
- 🧠 Natural language understanding
- 🌐 Unified search using Tavily
- 📦 Modular architecture
- ⚡ Fast and scalable workflow
- 🔍 Multi-domain research automation

- <!-- ========================================================= -->
<!--                  PROJECT DETAILS                          -->
<!-- ========================================================= -->

# 📁 Project Structure

The project follows a modular architecture where each component has a single responsibility.

```text
Research-Agent/
│
├── agent/
│   └── research_agent.py
│
├── tools/
│   ├── repository_search.py
│   ├── latest_news.py
│   ├── research_paper.py
│   └── new_tools.py
│
├── prompts/
│   └── system_prompt.py
│
├── config/
│   └── settings.py
│
├── main.py
├── requirements.txt
├── README.md
└── .env
```

---

# 📂 Directory Explanation

## 📁 agent/

Contains the main LangGraph agent responsible for:

- Intent analysis
- Tool routing
- Response generation
- Workflow execution

---

## 📁 tools/

Contains all search tools used by the Research Agent.

Current tools include:

- Repository Search
- Latest News Search
- New Developer Tool Search
- Research Paper Search

Each tool focuses on a single search domain, making the project modular and easy to extend.

---

## 📁 prompts/

Stores prompts used by the AI agent.

Keeping prompts separate from business logic makes them easier to maintain and update.

---

## 📁 config/

Contains application configuration such as:

- API settings
- Environment variables
- Constants
- Model configuration

---

## 📄 main.py

The main entry point of the application.

Responsibilities include:

- Initializing the agent
- Loading tools
- Starting the application
- Processing user queries

---

# 📸 Project Screenshots

Replace these placeholders with your own project screenshots.

---

## Home

```text
images/home.png
```

---

## Chat Interface

```text
images/chat.png
```

---

## Repository Search Output

```text
images/repository-search.png
```

---

## Latest News Output

```text
images/news-search.png
```

---

## Research Paper Output

```text
images/research-paper.png
```

---

## New Tool Search Output

```text
images/tool-search.png
```

---

# 💬 Example Queries

## Repository Search

```
Find the best LangGraph repositories.
```

```
Top FastAPI open-source projects.
```

```
Best Python AI repositories.
```

---

## Latest News

```
Latest AI news.
```

```
Latest OpenAI announcements.
```

```
Recent Google Gemini updates.
```

```
Latest Python news.
```

---

## Research Papers

```
Research papers on Agentic AI.
```

```
Latest RAG papers.
```

```
Research papers about Llama.
```

```
Recent LangGraph publications.
```

---

## New Developer Tools

```
New AI coding tools.
```

```
Latest Python frameworks.
```

```
Recently released MCP servers.
```

```
New LLM development tools.
```

---

# 🧩 Adding a New Search Tool

One of the biggest advantages of this project is its modular architecture.

To add a new search tool:

### Step 1

Create a new file inside

```
tools/
```

Example

```
youtube_search.py
```

---

### Step 2

Implement the search logic.

---

### Step 3

Register the tool inside the Research Agent.

---

### Step 4

Update the routing logic.

---

### Step 5

Done.

The agent can now use the new tool automatically.

---

# ⚙️ Configuration

The project uses environment variables for configuration.

Example

```
TAVILY_API_KEY=
```

Additional configuration can include:

- Search depth
- Maximum search results
- Timeout
- Language
- Model selection

---

# 🛡 Error Handling

The project includes robust error handling for common scenarios.

Examples:

- Invalid API key
- Network failure
- Empty search results
- Timeout
- Invalid user input
- API rate limits

The agent gracefully reports errors instead of crashing.

---

# 📈 Performance

The agent is designed for efficient execution.

Key optimizations:

- Intelligent tool routing
- Single-tool execution per request
- Modular architecture
- Lightweight workflow
- Fast API integration
- Minimal overhead

---

# 🚀 Future Roadmap

Planned features include:

- Memory support
- Conversation history
- Streaming responses
- Parallel tool execution
- Multi-agent collaboration
- Multiple LLM support
- MCP integration
- RAG integration
- Local LLM support
- Docker deployment
- REST API
- Web interface
- Authentication
- Search caching
- Citation support
- PDF export
- Report generation
- Voice input
- Voice output

---

# 🌍 Use Cases

Research Agent can be used for:

- Academic research
- AI research
- Software development
- Open-source exploration
- Technology monitoring
- Market research
- Competitive analysis
- Learning new technologies
- Developer productivity
- Daily technology updates

---

# 📚 References

This project is built using the following technologies:

- Python
- LangGraph
- LangChain
- Tavily Search API
- FastAPI (Optional)

Refer to the official documentation of each technology for more details.

---

# 💖 Acknowledgements

Special thanks to the open-source community and the teams behind:

- LangGraph
- LangChain
- Tavily
- Python

for providing powerful tools that made this project possible.

---

# ⭐ If You Like This Project

If this project helped you, consider giving it a ⭐ on GitHub.

Your support helps improve the project and encourages future development.

<!-- ========================================================= -->
<!--                  CONTRIBUTING & COMMUNITY                 -->
<!-- ========================================================= -->

# 🤝 Contributing

Contributions are always welcome!

Whether you're fixing bugs, improving documentation, adding new features, or optimizing performance, your contributions help make **Research Agent** better for everyone.

## How to Contribute

### 1. Fork the Repository

Click the **Fork** button at the top-right corner of this repository.

---

### 2. Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/Research-Agent.git
```

---

### 3. Create a New Branch

```bash
git checkout -b feature/your-feature-name
```

---

### 4. Make Your Changes

Add your improvements and commit them.

```bash
git add .
git commit -m "Added new feature"
```

---

### 5. Push Your Changes

```bash
git push origin feature/your-feature-name
```

---

### 6. Create a Pull Request

Open a Pull Request and describe your changes.

---

# 🐛 Reporting Bugs

Found a bug?

Please create a GitHub Issue and include:

- Bug description
- Steps to reproduce
- Expected behavior
- Screenshots (if available)
- Operating system
- Python version

---

# 💡 Feature Requests

Have an idea?

Open a Feature Request describing:

- What feature you'd like
- Why it would be useful
- Any implementation ideas (optional)

---

# 📝 Code Style

Please follow these guidelines:

- Use meaningful variable names
- Write clean and readable code
- Add comments where necessary
- Keep functions focused on a single responsibility
- Follow PEP 8 (Python Style Guide)

---

# 🧪 Testing

Before submitting a Pull Request, ensure:

- The project runs successfully
- No existing functionality is broken
- New code is tested
- Documentation is updated if needed

---

# 📜 License

This project is licensed under the **MIT License**.

You are free to:

- Use
- Modify
- Distribute
- Build upon

this project, provided that the original license is included.

See the `LICENSE` file for more details.

---

# 👨‍💻 Author

## Jaaydeep Prajapati

**AI & Python Developer**

Passionate about building intelligent AI applications, automation systems, and developer tools using modern AI frameworks.

### Areas of Interest

- Agentic AI
- LangGraph
- LangChain
- FastAPI
- Python
- Machine Learning
- LLM Applications
- AI Automation

---

# 🌐 Connect With Me

GitHub

```
https://github.com/jay-123-oss
```

LinkedIn

```
https://www.linkedin.com/in/YOUR_LINKEDIN_USERNAME
```

Portfolio

```
https://YOUR_PORTFOLIO_URL
```

---

# ⭐ Support the Project

If you found this project useful, please consider:

⭐ Starring the repository

🍴 Forking the project

🐛 Reporting bugs

💡 Suggesting new features

🤝 Contributing to the project

Every contribution, no matter how small, is appreciated.

---

# 🚀 Future Vision

Research Agent is just the beginning.

Future versions aim to support:

- 🤖 Multi-Agent Collaboration
- 🧠 Long-Term Memory
- 🔍 Deep Research Mode
- 🌍 Multi-language Search
- 📑 Automatic Report Generation
- 📊 Research Summarization
- 📝 PDF & Markdown Export
- 🎙️ Voice Input
- 🔊 Voice Output
- ⚡ Streaming Responses
- 🖥️ Web Dashboard
- 📱 Mobile Support
- 🧩 Plugin System
- ☁️ Cloud Deployment
- 🐳 Docker Support
- 🔗 MCP Integration
- 🧠 Multiple LLM Providers

---

# 🙏 Acknowledgements

A big thank you to the amazing open-source community and the creators of:

- Python
- LangGraph
- LangChain
- Tavily

for making modern AI development accessible and powerful.

---

<div align="center">

# ⭐ If You Like This Project...

Give it a ⭐ on GitHub!

It helps others discover the project and motivates future development.

---

Made with ❤️ using Python, LangGraph, LangChain & Tavily

</div>
