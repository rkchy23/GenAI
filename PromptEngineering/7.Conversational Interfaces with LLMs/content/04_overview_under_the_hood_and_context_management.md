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

# Part 3: How Chat Completion Works Under the Hood & Context Management

---

# Recap

In Part 1, we learned:
- What Chat Completion is
- Why it is better than traditional prompt-based generation
- The structure of chat messages
- The `role` and `content` fields

In Part 2, we explored:
- The three roles in Chat Completion
- System, User, and Assistant messages
- The importance of the System Prompt
- How the System Prompt controls the assistant's behavior

Now comes one of the most important questions.

---

# Does the Model Actually Remember Conversations?

Imagine having the following conversation.

```text
System:
You are a helpful travel planner.

User:
I'm planning a trip to Goa next month.

Assistant:
Great! Goa is an excellent destination.

User:
Can you recommend a beach resort?

Assistant:
Certainly! Here are a few options...

User:
What activities can I do there?
```

Notice something interesting. The assistant correctly understands that **"there"** refers to **Goa**. It feels like the model has remembered everything.

So naturally, many people ask:
- Does ChatGPT store previous messages?
- Does Gemini remember everything we say?
- Is the model learning during our conversation?
- Does it have memory like humans?

The answer is: **No.**

---

# The Illusion of Memory

Large Language Models do **not** have memory like humans. They don't permanently remember previous messages. Instead, every response is generated using the **entire conversation history** that is sent with the current request. This creates the **illusion of memory**.

---

# How Chat Completion Actually Works

Let's see what happens behind the scenes. Suppose the conversation is:

```text
System:
You are a travel planner.

User:
I'm visiting Goa.

Assistant:
Wonderful!

User:
Recommend a hotel.
```

When the user sends the final message, the application does **not** send only `Recommend a hotel.` Instead, it sends the complete conversation:

```text
System:
You are a travel planner.

User:
I'm visiting Goa.

Assistant:
Wonderful!

User:
Recommend a hotel.
```

The model reads everything again. It does **not** remember; it simply **reads the history** every time.

---

# Visual Representation

```text
Conversation History 
        │
        ▼
System Message
        │
        ▼
User Message 1
        │
        ▼
Assistant Message 1
        │
        ▼
User Message 2
        │
        ▼
Language Model 
        │
        ▼
Assistant Response
```

Every API request contains the complete conversation history.

---

# Step-by-Step Processing

Imagine this conversation:

### Step 1
User:
```text
Hello
```
Application sends:
```text
User:
Hello
```
Assistant:
```text
Hi!
```

---

### Step 2
User:
```text
How are you?
```
Now the application sends:
```text
User:
Hello

Assistant:
Hi!

User:
How are you?
```
Notice that the first conversation is included again.

---

### Step 3
User:
```text
Tell me a joke.
```
The application sends:
```text
User:
Hello

Assistant:
Hi!

User:
How are you?

Assistant:
I'm doing well!

User:
Tell me a joke.
```
Again, the entire conversation is transmitted.

---

# The Model Doesn't Store Anything

After generating a response, the language model forgets everything. It keeps no internal state. Think of the model as a calculator.

Example:
```
2 + 3
```
Calculator returns:
```
5
```
Later:
```
10 + 20
```
The calculator doesn't remember that you previously calculated `2 + 3`. Every calculation starts fresh. Language models behave the same way.

---

# Where Is the Conversation Stored?

The conversation is stored **by your application**, not by the LLM.
Examples:
- ChatGPT stores it in OpenAI's application.
- Your chatbot stores it in a database.
- Your FastAPI application stores it in memory or Redis.
- Your mobile app stores it locally.

Whenever the user sends a new message, your application retrieves previous messages and sends them again.

---

# Chat Completion Architecture

```text
                User
                  │
                  ▼
          Chat Application
                  │
          Stores Chat History
                  │
                  ▼
        Chat Completion API
                  │
                  ▼
        Language Model (LLM)
                  │
                  ▼
        Assistant Response
                  │
                  ▼
     Chat History Updated Again
```
Notice that the LLM itself stores nothing.

---

# Why Does the Assistant Feel Intelligent?

Because every request contains:
- Previous questions
- Previous answers
- System instructions
- User instructions

The model sees everything together. It predicts the next response based on the complete context.

---

# What Is a Context Window?

Every language model has a maximum amount of information it can process at once. This limit is called the **Context Window**. It defines how many tokens the model can consider while generating a response.

---

# What Are Tokens?

LLMs don't process words. They process **tokens**.

Example:
Sentence:
```
Chat Completion is amazing.
```
Possible tokens:
```
Chat
Completion
is
amazing
.
```

Another example:
```
FastAPI is awesome.
```
Tokens:
```
Fast
API
is
awesome
.
```
Different models tokenize text differently, but the idea remains the same.

---

# Example Context Window

Suppose a model supports `32,000 tokens`. Everything included in system messages, user messages, and assistant messages must fit within `32,000 tokens`. If the conversation becomes longer, older messages cannot all be included.

---

# What Happens When the Context Window Is Full?

Imagine a conversation lasting several hours. Eventually, the application cannot send everything. Some information must be removed. Otherwise, the request exceeds the model's limit.

---

# Context Management

To solve this problem, applications use **Context Management**. Context management decides:
- What should be kept
- What should be removed
- What should be summarized

---

# Strategy 1: Truncation

Truncation simply removes the oldest messages.

Example:
Before:
```text
Message 1
Message 2
Message 3
...
Message 50
```

After truncation:
```text
Message 30
Message 31
...
Message 50
```
Older conversation is discarded.

## Advantages
- Very simple
- Fast
- Low cost

## Disadvantages
- Important information may be lost.

---

# Strategy 2: Summarization

Instead of deleting old messages, they are summarized.

Example:
Old Conversation:
```
User discussed a Goa trip, preferred luxury hotels, wanted vegetarian restaurants, and planned a five-day vacation.
```

Instead of sending 50 messages, we send:
```text
Conversation Summary:
User is planning a five-day luxury trip to Goa. Prefers vegetarian food. Wants beach resorts.
```
The summary preserves important information.

## Advantages
- Saves tokens
- Retains important context
- Better user experience

---

# Strategy 3: Prioritization

Not every message is equally important. Important information is retained. Less important messages are discarded.

Example:
Keep:
- User preferences
- Names
- Goals
- Instructions
- Project details

Remove:
- Greetings
- Small talk
- Thank-you messages

Example:
Keep:
```
I'm allergic to peanuts.
```
Remove:
```
Hello!
Good morning.
Thanks!
Bye!
```

---

# Combining Strategies

Most production chat applications use multiple strategies.
```text
Old Messages ➔ Summarize ➔ Remove Greetings ➔ Keep Important Facts ➔ Send Recent Conversation
```
This provides excellent performance while staying within token limits.

---

# Real-World Example

Imagine building a banking chatbot.
Conversation:
```
Customer: I forgot my password.
Assistant: Please verify your identity.
Customer: My account number is ...
Assistant: Identity verified.
Customer: Can I also change my email address?
```
After 100 messages, you don't need every greeting. You only need:
- Customer identity
- Authentication status
- Current request
- Previous unresolved issues

Everything else can be summarized or removed.

---

# Best Practices for Context Management
- ✔ Keep important user preferences.
- ✔ Keep system prompts.
- ✔ Keep recent conversation.
- ✔ Summarize old conversations.
- ✔ Remove unnecessary greetings.
- ✔ Avoid sending duplicate information.
- ✔ Monitor token usage.
- ✔ Stay within the model's context window.

---

# Complete Flow of Chat Completion

```text
User Message
        │
        ▼
Retrieve Chat History
        │
        ▼
Apply Context Management
        │
        ▼
Create Message List
        │
        ▼
System Message
        │
        ▼
User Messages
        │
        ▼
Assistant Messages
        │
        ▼
Chat Completion API
        │
        ▼
Language Model
        │
        ▼
Generate Assistant Response
        │
        ▼
Store Response in Conversation History
```

---

# Interview Questions

### 1. Does ChatGPT have memory?
No. The model does not permanently remember conversations. Applications send previous conversation history with every request.

### 2. Why does ChatGPT appear to remember?
Because previous messages are included in every API request. The model reads them again before generating the next response.

### 3. What is a Context Window?
The maximum number of tokens that a language model can process in one request.

### 4. What happens if the context window is exceeded?
Older messages must be removed, summarized, or prioritized before sending the request.

### 5. Name three context management strategies.
- Truncation
- Summarization
- Prioritization

---

# Key Takeaways
- LLMs do **not** have real memory.
- Every API request contains the entire conversation history.
- The illusion of memory comes from repeatedly sending previous messages.
- The application—not the LLM—is responsible for storing conversation history.
- Every model has a limited context window measured in tokens.
- Long conversations require context management.
- The three most common context management strategies are **Truncation**, **Summarization**, and **Prioritization**.
- Effective context management is essential for building scalable, production-ready conversational AI systems.

---

# Session 7 Summary

In this session, you learned:
- The limitations of traditional prompt-based generation.
- Why Chat Completion APIs were introduced.
- The structure of chat messages.
- The three roles: **System**, **User**, and **Assistant**.
- The importance of the System Prompt.
- How Chat Completion works internally.
- Why LLMs do not possess true memory.
- The concept of context windows.
- Practical strategies for managing long conversations.

With these concepts, you are now equipped to design intelligent, scalable, and context-aware conversational AI applications using modern Chat Completion APIs.
