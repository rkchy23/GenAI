# 02. Building a ReAct Agent with LangChain

[← Previous Module: 01. Why LangChain for MAS](01_why_langchain_for_multi_agent_systems.md) | [Master Navigation Summary](summary.md) | [Next Module: 03. Building Centralized MAS with LangChain →](03_building_centralized_mas_with_langchain.md)

---

## 1. Step-by-Step Code Walkthrough

We construct a single ReAct-style agent equipped with real-time web search and conversation memory:

```python
import os
from dotenv import load_dotenv
from langchain.agents import initialize_agent, AgentType
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain.memory import ConversationBufferMemory

# 1. Environment Setup
load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")
tavily_api_key = os.getenv("TAVILY_API_KEY")

# 2. AI Model Setup (Gemini 2.5 Flash)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=google_api_key,
    temperature=0.3
)

# 3. Search Tool Integration
search = TavilySearchResults(
    tavily_api_key=tavily_api_key,
    max_results=2
)

# 4. Memory System
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# 5. Agent Creation (ReAct Zero-Shot)
agent = initialize_agent(
    tools=[search],
    llm=llm,
    agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION,
    memory=memory,
    verbose=True
)
```

---

## 2. ReAct Agent Internal Execution Loop

```
User Query: "What is the latest news about AI?"
     │
     ▼
[Thought]: Needs current 2026 information. Select Tavily Search tool.
     │
     ▼
[Action]: tavily_search(query="latest AI news")
     │
     ▼
[Observation]: Returns top 2 web search results.
     │
     ▼
[Thought]: Summarize web results with Gemini model context.
     │
     ▼
[Final Output]: Delivers factual summary to user & updates memory.
```

---

## 3. Summary & Transition

This single ReAct agent provides the foundation for individual agent reasoning.

In **Module 03**, we scale up to build a **Centralized Multi-Agent System** using LangChain and the Manager/Worker design pattern.

---

[← Previous Module: 01. Why LangChain for MAS](01_why_langchain_for_multi_agent_systems.md) | [Master Navigation Summary](summary.md) | [Next Module: 03. Building Centralized MAS with LangChain →](03_building_centralized_mas_with_langchain.md)
