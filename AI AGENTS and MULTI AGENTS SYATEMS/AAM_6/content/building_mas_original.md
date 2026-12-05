SUMMARY: BUILDING MULTI-AGENT SYSTEMS 
Objective 
By the end of this session, students will be able to: 
● Build a multi-agent system in LangChain using a Centralized architecture, applying the 
Manager/Worker design pattern. 
● Build a multi-agent system in LangChain using a Decentralized architecture, exploring peer-based 
coordination. 
● Build a multi-agent system in LangChain using a Hybrid architecture, combining centralized and 
decentralized features. 
● Familiarity with CrewAI components, understanding roles, tasks, processes, and shared memory. 
● Build a simple collaborative multi-agent workflow in CrewAI, integrating agents, roles, and task 
orchestration for hands-on experimentation 
Note: 
All the code files that are required for this session are present in the drive folder 
Code_folder:  
Learner's_code_folder
Now that we’ve covered all the theoretical foundations of Multi-Agent Systems—understanding the 
architecture, communication patterns, and design strategies—it's time to bring these concepts to life. 
In the next part, we will switch gears from theory to practice and explore how to actually build and 
orchestrate multi-agent systems using LangChain and CrewAI. 
We’ll start by understanding how LangChain helps us create intelligent agents, manage task flows, and 
chain LLM reasoning. Then, we’ll introduce CrewAI to see how it can coordinate multiple agents 
efficiently, mirroring the MAS patterns we learned earlier. 
So, let’s dive in and start turning our MAS concepts into real, working systems but first understand 
why langchain is good option to choose  while MAS , as we already know  advantages of langchain in 
building in the ai application , some key points are as:  
1. Native LLM Integration 
● LangChain is designed for LLM orchestration. 
● MAS often involves multiple agents communicating, reasoning, and acting on information. 
LangChain provides built-in abstractions for LLM chains, memory, and tools, making it easy 
to implement agents that can reason, act, and collaborate. 
● Example: Each agent can be a Chain with its own prompt, memory, and tools, simplifying 
modular MAS design. 
2. Easy Tool & API Integration 
● Agents often need external tools like search engines, calculators, or APIs. 
● LangChain allows you to wrap these tools easily as Tool objects which agents can call 
dynamically. 
● Example: One agent can fetch real-time news via DuckDuckGo, another can summarize it, and a 
third can produce insights — all orchestrated seamlessly. 
3. Built-in Memory Management 
● MAS agents often require stateful behavior, remembering context across multiple steps or 
conversations. 
● LangChain provides memory classes (like ConversationBufferMemory or VectorStoreMemory) 
that are plug-and-play. 
● Example: One agent can track task completion while another tracks user preferences — memory 
is automatically handled. 
4. Modular & Extensible Design 
● MAS systems can get complex with many interacting agents. 
● LangChain encourages a modular design: 
○ Each agent is a chain or agent object. 
○ Tools are reusable across agents. 
○ You can swap LLM models, tools, or prompts without breaking the system. 
1. Hands-on Session: Building Multi-agent system using Langchain 
In the last session, we explored Multi-Agent Systems (MAS) and their key architectures. A MAS 
consists of multiple intelligent agents that interact to achieve individual or collective goals. We discussed 
three main types of architectures: 
1. Centralized Architecture: All agents are coordinated by a single central controller that manages 
communication and task allocation. 
2. Decentralized Architecture: Agents operate independently, communicate directly with each 
other, and coordinate without a central controller. 
 
3. Hybrid Architecture: Combines aspects of both centralized and decentralized systems, where 
some coordination is centralized while agents retain autonomy in decision-making. 
 
We also saw how these architectures function in practice and how agent interactions differ across each 
type. 
Build React-Agent  step by step: 
Let's see an agent-powered chatbot, as we have learned about React Agent, let's take an example of React 
and build one. 
 
1. Imports and Setup 
from json import load 
from dotenv import load_dotenv 
import os 
from langchain.agents import initialize_agent, AgentType 
from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_community.tools.tavily_search import 
TavilySearchResults 
from langchain.memory import ConversationBufferMemory 
 
# Load environment variables from .env file (for API keys) 
load_dotenv() 
 
# Import LangChain components for building the AI agent 
2. Agent Initialization 
def simple_customer_support(): 
  google_api_key = os.getenv("GOOGLE_API_KEY") 
  tavily_api_key = os.getenv("TAVILY_API_KEY") 
   # Get API keys from environment variables for Gemini and Tavily 
services 
 
3. AI Model Setup 
 
llm = ChatGoogleGenerativeAI( 
  model="gemini-2.5-flash", 
  google_api_key=google_api_key, 
  temperature=0.3 
) 
 
# Google Gemini LLM: Uses "gemini-2.5-flash" model (fast, efficient 
version) 
# Temperature 0.3: Makes responses more focused and deterministic 
(less creative) 
4. Search Tool Integration 
search = TavilySearchResults( 
  tavily_api_key=tavily_api_key, 
  max_results=2 
) 
 
 
# Tavily Search: Real-time web search tool 
# Max 2 results: Limits to top 2 most relevant search results 
 
5. Memory System 
memory = ConversationBufferMemory( 
  memory_key="chat_history", 
  return_messages=True 
) 
 
# Conversation Memory: Remembers previous chat messages 
# Maintains context across multiple user interactions 
 
6. Agent Creation 
agent = initialize_agent( 
 
  tools=[search], 
  llm=llm, 
  agent=AgentType.STRUCTURED_CHAT_ZERO_SHOT_REACT_DESCRIPTION, 
  memory=memory, 
  verbose=True 
) 
 
 
# This creates an intelligent agent that can: 
# - Use tools (web search) 
# - Reason about when to search vs use existing knowledge 
# - Remember conversation history 
# - Show reasoning process (verbose=True) 
7. Chat Loop 
while True: 
  user_input = input("💬 You: ") 
   if user_input.lower() in ['quit', 'exit']: 
      break 
     
  try: 
      response = agent.invoke(user_input) 
      print(f"\n🤖 Agent: {response.content}\n") 
  except Exception as e: 
      print(f"❌ Error: {e}\n") 
 
 
# Continuous conversation until user types "quit" 
# Error handling for API issues 
# Displays responses from the agent 
[Full exact original content persisted]
