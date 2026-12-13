
<style>
    /* ===================================================
   Modern Markdown Documentation Theme
   Inspired by GitHub + VS Code Dark
=================================================== */

:root{
    --bg:#0d1117;
    --card:#161b22;
    --border:#30363d;

    --text:#e6edf3;
    --muted:#8b949e;

    --blue:#58a6ff;
    --green:#3fb950;
    --yellow:#d29922;
    --red:#f85149;
    --purple:#bc8cff;
    --cyan:#79c0ff;

    --code-bg:#161b22;
    --inline-code:#79c0ff;
}

body{
    background:var(--bg);
    color:var(--text);
    font-family:
        "Segoe UI",
        Roboto,
        Helvetica,
        Arial,
        sans-serif;

    line-height:1.8;
    max-width:1100px;
    margin:auto;
    padding:50px;
}

/* ===========================================
   HEADINGS
=========================================== */

h1{
    color:var(--blue);
    border-bottom:3px solid var(--blue);
    padding-bottom:12px;
    margin-top:60px;
    font-size:42px;
}

h2{
    color:var(--green);
    border-left:6px solid var(--green);
    padding-left:15px;
    margin-top:45px;
    font-size:30px;
}

h3{
    color:var(--yellow);
    margin-top:35px;
    font-size:24px;
}

h4{
    color:var(--purple);
    margin-top:30px;
}

/* ===========================================
   PARAGRAPH
=========================================== */

p{
    font-size:18px;
    color:var(--text);
}

/* ===========================================
   LISTS
=========================================== */

ul{
    margin-left:25px;
}

li{
    margin:10px 0;
}

/* ===========================================
   TABLES
=========================================== */

table{
    width:100%;
    border-collapse:collapse;
    margin:30px 0;
    overflow:hidden;
    border-radius:10px;
}

th{
    background:#1f6feb;
    color:white;
    padding:15px;
    text-align:left;
}

td{
    background:#161b22;
    padding:14px;
    border:1px solid #30363d;
}

tr:nth-child(even) td{
    background:#21262d;
}

/* ===========================================
   BLOCKQUOTE
=========================================== */

blockquote{
    border-left:6px solid var(--blue);
    background:#161b22;
    padding:20px;
    border-radius:8px;
    color:#c9d1d9;
    margin:25px 0;
}

/* ===========================================
   CODE BLOCK
=========================================== */

pre{
    background:var(--code-bg);
    border-radius:10px;
    border:1px solid var(--border);
    padding:20px;
    overflow:auto;
    font-size:15px;
}

code{
    font-family:
        Consolas,
        "Courier New",
        monospace;
}

:not(pre)>code{
    background:#21262d;
    color:var(--inline-code);
    padding:4px 8px;
    border-radius:6px;
}

/* ===========================================
   HORIZONTAL LINE
=========================================== */

hr{
    border:none;
    height:2px;
    background:#30363d;
    margin:60px 0;
}

/* ===========================================
   LINKS
=========================================== */

a{
    color:#58a6ff;
    text-decoration:none;
}

a:hover{
    text-decoration:underline;
}

/* ===========================================
   NOTES
=========================================== */

.note{
    background:#0f3d2e;
    border-left:6px solid #3fb950;
    padding:20px;
    border-radius:8px;
}

.warning{
    background:#472800;
    border-left:6px solid #d29922;
    padding:20px;
    border-radius:8px;
}

.danger{
    background:#4b1113;
    border-left:6px solid #f85149;
    padding:20px;
    border-radius:8px;
}

/* ===========================================
   SCROLLBAR
=========================================== */

::-webkit-scrollbar{
    width:10px;
}

::-webkit-scrollbar-thumb{
    background:#444;
    border-radius:10px;
}

::-webkit-scrollbar-track{
    background:#111;
}

/* ===========================================
   MERMAID DIAGRAMS STYLING (DARK MODE)
=========================================== */
.mermaid {
    background: #0d1117 !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363d;
    margin: 30px 0;
    display: flex;
    justify-content: center;
}

.mermaid svg {
    max-width: 100% !important;
    height: auto !important;
}

/* Nodes Background & Borders */
.mermaid .node rect,
.mermaid .node circle,
.mermaid .node polygon,
.mermaid .node path,
.mermaid .node ellipse {
    fill: #161b22 !important;
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}

/* Node Text Color */
.mermaid .node .label,
.mermaid .node text,
.mermaid .node span,
.mermaid .node div {
    color: #e6edf3 !important;
    fill: #e6edf3 !important;
}

/* Default Subgraphs (Clusters) */
.mermaid .cluster rect {
    fill: #0d1117 !important;
    stroke: #30363d !important;
    stroke-width: 2px !important;
}

.mermaid .cluster .label,
.mermaid .cluster text {
    fill: #8b949e !important;
    color: #8b949e !important;
    font-weight: bold !important;
}

/* Custom Colored Subgraphs (Red/Green) */
.mermaid .cluster[id*="Without_RAG"] rect,
.mermaid .cluster[id*="Static_Embeddings"] rect {
    fill: #2d1a1a !important;
    stroke: #f85149 !important;
}
.mermaid .cluster[id*="Without_RAG"] .label,
.mermaid .cluster[id*="Without_RAG"] text,
.mermaid .cluster[id*="Static_Embeddings"] .label,
.mermaid .cluster[id*="Static_Embeddings"] text {
    fill: #f85149 !important;
    color: #f85149 !important;
}

.mermaid .cluster[id*="With_RAG"] rect,
.mermaid .cluster[id*="Contextual_Embeddings"] rect {
    fill: #0f3d2e !important;
    stroke: #3fb950 !important;
}
.mermaid .cluster[id*="With_RAG"] .label,
.mermaid .cluster[id*="With_RAG"] text,
.mermaid .cluster[id*="Contextual_Embeddings"] .label,
.mermaid .cluster[id*="Contextual_Embeddings"] text {
    fill: #3fb950 !important;
    color: #3fb950 !important;
}

/* Connecting Lines & Arrows */
.mermaid .edgePath .path {
    stroke: #8b949e !important;
    stroke-width: 1.8px !important;
}

.mermaid .marker,
.mermaid marker {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}

/* Edge Labels (Text on Lines) */
.mermaid .edgeLabel text,
.mermaid .edgeLabel span {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}

.mermaid .edgeLabel rect {
    fill: #0d1117 !important;
    stroke: none !important;
}

/* Timeline & Sequence Diagram Specifics */
.mermaid .actor {
    stroke: #388bfd !important;
    fill: #161b22 !important;
    rx: 6px;
    ry: 6px;
}
.mermaid text.actor,
.mermaid text.actor > tspan {
    fill: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageText {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid #arrowhead,
.mermaid #crosshead,
.mermaid #filled-head {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}
.mermaid .sequenceNumber {
    fill: #ffffff !important;
    font-weight: 700 !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #388bfd !important;
    stroke-width: 1.2px !important;
}
.mermaid .noteText,
.mermaid .noteText > tspan {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .labelBox {
    fill: #161b22 !important;
    stroke: #58a6ff !important;
}
.mermaid .labelText,
.mermaid .labelText > tspan {
    fill: #58a6ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopText,
.mermaid .loopText > tspan {
    fill: #79c0ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopLine {
    stroke: #58a6ff !important;
    stroke-width: 1.5px !important;
}
.mermaid .section {
    stroke: #30363d !important;
    fill: #0d1117 !important;
}

/* ===========================================
   CODE BLOCKS HIGH CONTRAST (DARK MODE FIX)
=========================================== */
pre, pre code {
    color: #e6edf3 !important;
}

/* Ensure variables, operators, and punctuation are readable in dark mode */
.token.operator,
.token.punctuation,
.token.property,
.token.variable,
.token.class-name,
.token.constant,
.token.symbol,
.token.tag,
.token.attr-name,
.token.selector,
.token.namespace,
.token.plain-text,
.hljs-variable,
.hljs-template-variable,
.hljs-attribute,
.hljs-tag,
.hljs-regexp,
.hljs-link,
.hljs-name,
.hljs-selector-id,
.hljs-selector-class,
.hljs-punctuation,
.hljs-operator {
    color: #e6edf3 !important;
}

.token.punctuation,
.hljs-punctuation {
    color: #8b949e !important; /* Muted grey for brackets/colons */
}
</style>
# Session 7: Conversational Interfaces with LLMs

# Part 8: Hands-on Session — Building a Multi-turn Chat with Gemini

---

# Objective

In this hands-on session, we will learn how to build a real conversational AI using the **Google Gemini SDK**. By the end of this section, you will understand:
- How to initialize the Gemini client
- How to send a single prompt
- Why single prompts have no memory
- How to create a multi-turn chat session
- How Gemini maintains conversation context
- How to inspect the conversation history
- What actually happens behind the scenes

---

# Prerequisites

Before running the examples, make sure you have:
- Python 3.10+
- Google Gemini API Key
- Google GenAI SDK installed

Install the SDK:
```bash
pip install google-genai
```

---

# Step 1: Import the Gemini SDK

```python
from google import genai
```
This imports Google's official Gemini SDK, which allows Python applications to communicate with Gemini models.

---

# Step 2: Create the Gemini Client

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)
```
Replace `YOUR_API_KEY` with your actual Gemini API key. This client will be responsible for communicating with Google's servers.

---

# Single Prompt Example

Let's first use Gemini like a traditional Text Completion model.

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="How does AI work?"
)

print(response.text)
```

---

# Output

Example:
```text
Artificial Intelligence (AI) works by enabling computers to learn patterns from data, make predictions, and perform tasks that typically require human intelligence.
```

---

# Observation

This works perfectly. However, if we immediately ask another question: "Can you explain it more simply?" using another `generate_content()` call, Gemini treats it as a **brand-new request**. There is **no conversation** and **no context**.

---

# Why?

Because every call to `generate_content()` is completely independent. The model receives only the current prompt.

---

# Limitation of Single Prompts

```
Prompt 1 ➔ Response
Prompt 2 ➔ Response
Prompt 3 ➔ Response
```
No relationship exists between prompts.

---

# Building a Real Chat

Real conversations require:
- Memory (through prompt history)
- Context
- Multiple turns

For this, Gemini provides a **Chat API**.

---

# Creating a Chat Session

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)

chat = client.chats.create(
    model="gemini-2.5-flash"
)
```

---

# What Happened Here?

This line creates a new conversation. Think of it as opening a new chat window. The `chat` object now becomes responsible for:
- Maintaining conversation history
- Sending user messages
- Receiving assistant replies
- Preserving context

---

# First Conversation

```python
response = chat.send_message(
    "I have 2 dogs in my house."
)

print(response.text)
```

---

# Possible Output

```text
That's wonderful! Dogs make excellent companions. What breed are they?
```

---

# Second Conversation

Now send another message.

```python
response = chat.send_message(
    "How many paws are in my house?"
)

print(response.text)
```

---

# Output

```text
If you have two dogs, and each dog has four paws, there are 8 paws in your house.
```

---

# Why Did It Work?

Notice something interesting. We never repeated "I have 2 dogs." Yet the model correctly answered "8 paws". It appears as though Gemini remembered.

But remember: the model doesn't have memory. The SDK simply resent the previous conversation.

---

# Complete Example

```python
from google import genai

# Initialize client
client = genai.Client(
    api_key="YOUR_API_KEY"
)

# Create a chat session
chat = client.chats.create(
    model="gemini-2.5-flash"
)

# First message
response = chat.send_message(
    "I have 2 dogs in my house."
)

print(response.text)

# Second message
response = chat.send_message(
    "How many paws are in my house?"
)

print(response.text)

# Display conversation history
print("\nConversation History:\n")

for message in chat.get_history():
    print(
        f"{message.role.capitalize()}: {message.parts[0].text}"
    )
```

---

# Sample Output

```text
Model: That's wonderful!
User: I have 2 dogs in my house.
Model: Dogs are amazing companions!
User: How many paws are in my house?
Model: Two dogs have eight paws.
```

---

# Step-by-Step Code Explanation

Let's understand each line in detail.

### Step 1
```python
from google import genai
```
This imports Google's official Gemini SDK. Without this module, Python cannot communicate with Gemini.

### Step 2
```python
client = genai.Client(
    api_key="YOUR_API_KEY"
)
```
Creates the Gemini client. The API key authenticates you, identifies your project, and allows access to Gemini models. Think of it like logging into Google's AI service.

### Step 3
```python
chat = client.chats.create(
    model="gemini-2.5-flash"
)
```
This starts a brand-new conversation. The returned `chat` object manages conversation history, message ordering, assistant replies, and context preservation. Think of it like opening WhatsApp and starting a new chat.

### Step 4
```python
chat.send_message(
    "I have 2 dogs."
)
```
The SDK automatically creates:
```json
{
    "role": "user",
    "content": "I have 2 dogs."
}
```
You never have to create the JSON manually.

### Step 5
```python
print(response.text)
```
Displays the assistant's reply. Example: "That's wonderful!"

### Step 6
```python
chat.send_message(
    "How many paws are in my house?"
)
```
This is where Chat Completion becomes powerful. The SDK sends:
```text
User: I have 2 dogs.
Assistant: That's wonderful.
User: How many paws are in my house?
```
The assistant now has sufficient context.

### Step 7
```python
for message in chat.get_history():
```
This retrieves the complete conversation history maintained by the SDK. It helps developers debug conversations, save chat history, display previous messages, and continue conversations later.

---

# Visualizing the Conversation

```
User: I have 2 dogs. ➔ Assistant: Dogs are wonderful. ➔ User: How many paws? ➔ Assistant: 8 paws.
```
Every turn is automatically stored.

---

# What Happens Internally?

The SDK maintains something similar to:
```json
[
    {
        "role": "user",
        "content": "I have 2 dogs."
    },
    {
        "role": "assistant",
        "content": "Dogs are wonderful."
    },
    {
        "role": "user",
        "content": "How many paws?"
    }
]
```
Whenever you call `chat.send_message()`, the SDK sends the **entire conversation history** to Gemini.

---

# Architecture

```text
User ➔ Chat SDK ➔ Store History ➔ Create Message List ➔ Gemini API ➔ LLM ➔ Assistant Response ➔ Append History ➔ Display Output
```

---

# Why Does the Model Appear to Remember?

It doesn't. Instead, every request contains previous user messages and previous assistant messages. The model simply reads them again.

---

# Important Insight

The following methods behave differently:

## Without Chat
```python
generate_content()
```
Every request is independent.

## With Chat
```python
chat.send_message()
```
Every request contains conversation history.

---

# Comparison

| Feature | generate_content() | chat.send_message() |
|---|---|---|
| Single Prompt | ✅ | ❌ |
| Multi-turn Chat | ❌ | ✅ |
| Context Awareness | ❌ | ✅ |
| Conversation History | ❌ | ✅ |
| Suitable for Chatbots | ❌ | ✅ |

---

# Interview Questions

### 1. What is the difference between `generate_content()` and `chat.send_message()`?
`generate_content()` handles independent prompts, while `chat.send_message()` maintains conversation history for multi-turn interactions.

### 2. Does Gemini remember previous messages?
No. The SDK stores conversation history and sends it with every request.

### 3. What does `chat.get_history()` return?
It returns all previous user and assistant messages in the current chat session.

### 4. Why is the Chat API preferred for chatbots?
Because it automatically manages conversation history and context.

### 5. What happens if a new chat session is created?
A completely new conversation begins. Previous history is not automatically included.

---

# Best Practices
- ✔ Use `generate_content()` for one-time tasks.
- ✔ Use `chat.send_message()` for conversational applications.
- ✔ Store conversation history in your database if conversations must continue across sessions.
- ✔ Monitor token usage as conversations grow.
- ✔ Apply summarization or truncation for long chats.

---

# Key Takeaways
- `generate_content()` is suitable for single-turn interactions.
- `chat.send_message()` enables multi-turn conversations.
- The Gemini SDK automatically maintains conversation history.
- Every new message includes previous conversation context.
- The model appears to remember because previous messages are resent with each request.
- Developers can inspect the conversation using `chat.get_history()`.
- Multi-turn conversations are implemented through **prompt engineering**, not actual memory.

---

# What's Next?

In **Part 9**, we'll explore one of the most important concepts in LLMs:
## Context Window
You'll learn:
- What is a Context Window?
- Why every model has a token limit
- What happens when the limit is exceeded
- Why models appear to "forget" older messages
- How context windows affect real-world AI applications
