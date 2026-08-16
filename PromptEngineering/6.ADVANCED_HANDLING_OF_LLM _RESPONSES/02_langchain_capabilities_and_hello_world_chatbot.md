# Module 2: LangChain Capabilities & Hello World Chatbot

### Objective
By the end of this module, you will be able to:
- Explain the 10 core capabilities of the LangChain framework.
- Setup environment variables and write a basic Python script using LangChain to invoke a Gemini model.

---

### LangChain Capabilities Overview

To build a production-ready application, you need multiple supporting components alongside the LLM. LangChain groups these capabilities into structured modules:

1.  **LLM Integration (Language Understanding):** Plug in any foundation model (Gemini, GPT, Claude, Llama) and switch between them by changing a single class instantiation.
2.  **Prompt Management (Reusable Templates):** Create dynamic templates using variables (e.g., `{candidate_name}`, `{job_title}`). This keeps instructions structured and decoupled from the code.
3.  **Chains (Multi-step Logic):** Combine multiple components into a single pipeline (e.g., Prompt Template ➔ LLM ➔ Output Parser).
4.  **Memory (State Management):** Save and load chat history automatically, making conversations natural and context-aware.
5.  **Tools (External Actions):** Equip the LLM with search engines, calculators, file readers, or custom APIs to fetch live data or compute math.
6.  **Agents (Autonomous Planning):** Let the LLM dynamically decide which tools to execute and in what order to solve a user's request.
7.  **Retrieval (RAG):** Load, split, index, and retrieve custom text files (like PDF policies) so the model answers questions based on real company data without hallucinating.
8.  **Streaming Output (Real-time UX):** Stream token responses letter-by-letter to the frontend instead of waiting for the full response to build.
9.  **Batch Processing (Bulk Execution):** Process massive inputs concurrently using ready-made multi-threading methods.
10. **Deployment (LangServe):** Instantly wrap your chains into production-ready REST APIs.

---

### Hands-on: "Hello World" Chatbot in LangChain

Let's build a simple chatbot that connects to the Gemini model using LangChain.

#### Step 1: Install Required Libraries
Open your terminal and install the integration package for Google Gemini and the environment manager:
```bash
pip install langchain-google-genai python-dotenv
```

#### Step 2: Configure Environment Variables
Create a file named `.env` in your project root directory and add your Gemini API key:
```env
GOOGLE_API_KEY=your_actual_api_key_here
```

#### Step 3: Write the Code
Create a file named `hello_chatbot.py` and add the following Python code:

```python
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load environment variables from the .env file
load_dotenv()

# Initialize the Gemini model using the LangChain wrapper
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Invoke the model with a single query
response = llm.invoke("Explain quantum computing in simple terms")

# Print the text content of the response
print(response.content)
```

---

### Key Concepts

#### What is `.invoke()`?
The `.invoke()` method is the standard interface in LangChain (specifically within LangChain's Runnable Protocol) used to execute a model, tool, or chain once with a single input.

*   **Synchronous Execution:** It sends the input, blocks execution, waits for the API response, and returns a structured message object (usually `AIMessage`).
*   **Format:** In the code above, `response` is an `AIMessage` object, and `response.content` contains the generated text.
