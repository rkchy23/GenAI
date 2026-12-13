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

# Part 11: Cost Management Strategies & OpenAI-Compatible Gemini SDK

---

# Introduction

So far in this session, we've learned:
- Chat Completion
- Message roles
- Context Windows
- Context Management Strategies

At this point, you might think Context Management is only about handling token limits. But in production AI systems, it solves another equally important problem:
> **Reducing API Cost**

Every request sent to an LLM costs money. The more tokens you send, the more tokens the model generates, the more you pay. This makes Context Management one of the most important techniques for building scalable AI applications.

---

# How LLM Pricing Works

Almost every commercial LLM charges based on Input Tokens and Output Tokens. Simply put:
$$\text{Cost} = \text{Input Tokens} + \text{Output Tokens}$$

If you send a very large prompt, you pay more. If the model generates a long response, you pay even more. Every request follows this pricing model.

## Example
Suppose your prompt contains `1,500 input tokens`. The model generates `500 output tokens`.
Total billable tokens: `2,000 tokens`.

Every request follows this pricing model.

---

# Why Long Conversations Become Expensive

Imagine a chatbot conversation:
- **Turn 1:** 100 tokens
- **Turn 2:** 200 tokens
- **Turn 5:** 700 tokens
- **Turn 15:** 2,500 tokens

If you resend the entire history every time, the token count keeps increasing. Eventually, every new message becomes expensive.

## Example
Suppose one customer chats with your assistant 20 times. Every request contains the system prompt, previous user messages, and previous assistant replies. Instead of sending `100 tokens`, you may now be sending `5,000 tokens` for every request.

Now imagine `10,000 users` doing this. The costs grow dramatically.

---

# Real-World Scenario

Imagine you're building an AI travel assistant.
Conversation:
```
User: Plan a Goa trip. ➔ Discuss hotels ➔ Discuss beaches ➔ Discuss restaurants ➔ Discuss transport ➔ Discuss shopping ➔ Discuss weather.
```
By the end, your application may be sending `3,000+ tokens` every time the user asks: "Where should I eat tonight?".

Most of those earlier messages are no longer necessary.

---

# Context Management Saves Money

This is where Context Management becomes valuable. Instead of sending everything, we optimize the prompt. Three techniques help us achieve this.

---

# Strategy 1: Summarization = Compress + Save

Suppose your chatbot has handled seven messages. Instead of sending:
```text
User: I want to visit Goa.
Assistant: Great.
User: We'll travel for three days.
Assistant: Wonderful.
User: We're a couple.
Assistant: Excellent.
User: We love beaches.
```

We summarize:
```text
Summary:
User is planning a 3-day couple's trip to Goa and prefers beach destinations.
```

### Token Savings
- **Before:** 7 messages ≈ 600 tokens
- **After summarization:** 1 summary ≈ 70 tokens

The assistant still understands the conversation, but the prompt becomes much smaller.

## Benefits
- ✔ Lower API cost
- ✔ Smaller prompts
- ✔ Faster inference
- ✔ Better scalability

---

# Strategy 2: Truncation = Drop Irrelevant History

Suppose the conversation begins with greetings and general chat:
```text
Hello!
How are you?
Nice to meet you.
Tell me about AI.
Thanks.
```
Much later, the user asks: "Explain supervised learning." Do we still need the greetings? No. Remove them.

### Before
```
Hi
Hello
How are you
Tell me about AI
Explain supervised learning
```

### After
```
Explain supervised learning
```
Only relevant information remains.

## Benefits
- ✔ Smaller prompts
- ✔ Lower cost
- ✔ Faster responses

---

# Strategy 3: Prioritization = Keep High-Value Information

Suppose you're building a medical assistant.
Conversation:
```text
User: I feel tired every morning.
User: I watched Netflix all night 😂
User: Should I see a doctor?
```
Only one message is medically important.

**Keep:** "User feels tired every morning. Should they see a doctor?"
**Remove:** "Watched Netflix 😂"

The model remains focused while processing fewer tokens.

## Why Prioritization Saves Money
Instead of sending `800 tokens`, you might only send `120 tokens`. The assistant still has everything it needs.

---

# Cost Optimization Workflow

```text
Long Conversation ➔ Remove Small Talk ➔ Summarize Older Messages ➔ Keep Important Facts ➔ Retrieve Relevant Context ➔ LLM ➔ Lower Cost
```

---

# Example Cost Comparison

### Without Context Management
```
Prompt (3,500 tokens) ➔ LLM ➔ 500-token response ➔ 4,000 billable tokens
```

### With Context Management
```
Prompt (450 tokens) ➔ LLM ➔ 500-token response ➔ 950 billable tokens
```
This is a huge reduction.

## Scaling Example
Imagine `1,000 users`, each sending `20 requests`:
- **Without optimization:** 20 million tokens/day
- **With optimization:** 6 million tokens/day

This can reduce cloud costs dramatically.

---

# Questions Every AI Engineer Should Ask

Before sending any request, ask yourself:
1. **Does the model really need this information?**
2. **Is this worth paying for?**

---

# Great Prompt Engineering Is Also Great Cost Engineering

Many beginners think Prompt Engineering is only about improving responses. Professional AI engineers know it also means:
- Lower latency
- Better scalability
- Reduced API bills
- Faster inference

---

# OpenAI-Compatible Gemini SDK

Now let's explore another exciting feature. Suppose you've already built an application using OpenAI GPT (Chat Completions API, Function Calling, etc.), and now your organization wants to try Google's Gemini. Do you have to rewrite everything?

Fortunately, **No.**

---

# Gemini Supports OpenAI-Compatible APIs

Google's latest Gemini SDK supports the OpenAI Chat Completions format. This means much of your existing code can remain unchanged. Only a few configuration values need to be updated.

---

# What Needs to Change?

Only three things:

### 1. Change the API Key
Instead of `api_key = "OPENAI_API_KEY"`, use `api_key = "GEMINI_API_KEY"`.

### 2. Change the Base URL
```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
```
Now the OpenAI SDK communicates with Gemini.

### 3. Change the Model Name
Instead of `model="gpt-4o"`, use `model="gemini-2.5-flash"` or `model="gemini-2.5-pro"`.

---

# Chat Completion Example

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_GEMINI_API_KEY",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": "Explain FastAPI."
        }
    ]
)

print(response.choices[0].message.content)
```
Notice how familiar the code looks.

---

# Function Calling

Gemini also supports OpenAI-style Tool Calling.

Example:
```python
response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)
```
Existing function definitions usually remain unchanged.

---

# Benefits of OpenAI Compatibility
- ✔ Minimal migration effort
- ✔ Reuse existing code
- ✔ Easier experimentation
- ✔ Compare GPT and Gemini
- ✔ Switch providers with minimal changes

---

# Migration Summary

| Feature | Change Required? |
|---|---|
| API Key | ✅ |
| Base URL | ✅ |
| Model Name | ✅ |
| Messages Format | ❌ |
| Function Calling | ❌ (mostly compatible) |
| Chat Completion Logic | ❌ |

Most business logic remains unchanged.

---

# Real-World Example

Suppose your company built an AI chatbot using GPT. Now management wants to compare GPT-4o and Gemini 2.5 Flash. Instead of rewriting the application, developers simply change the API Key, Base URL, and Model Name. Everything else continues to work.

---

# Best Practices
- ✔ Monitor token usage.
- ✔ Summarize long conversations.
- ✔ Remove unnecessary history.
- ✔ Prioritize important information.
- ✔ Cache repeated prompts when appropriate.
- ✔ Choose models based on cost, speed, context window, and accuracy.
- ✔ Measure cost before deploying to production.

---

# Interview Questions

### 1. How are LLM API costs calculated?
Most providers charge based on input tokens and output tokens.

### 2. Why does Context Management reduce cost?
Because fewer tokens are sent to the model, resulting in lower API usage.

### 3. Which Context Management strategy usually saves the most tokens?
Summarization, because it compresses many messages into a short summary while preserving meaning.

### 4. What changes are required to migrate from OpenAI Chat Completions to Gemini's OpenAI-compatible endpoint?
Typically only the API Key, Base URL, and Model Name. The rest of the application usually remains unchanged.

### 5. Why is Prompt Engineering important for production systems?
Prompt Engineering improves response quality, cost efficiency, latency, and scalability.

---

# Key Takeaways
- LLM pricing is primarily based on **input and output tokens**.
- Long conversations increase API costs because previous messages are resent with every request.
- **Summarization**, **Truncation**, and **Prioritization** reduce both token usage and costs.
- Good Context Management is essential for scalable AI applications.
- Google's Gemini SDK supports **OpenAI-compatible APIs**, allowing developers to reuse most of their existing Chat Completions code with only minor configuration changes.
- Great Prompt Engineering isn't just about improving responses—it's also about building fast, scalable, and cost-effective AI systems.

---

# Session 7 Conclusion

Congratulations! 🎉 You have now completed **Session 7: Conversational Interfaces with LLMs**.

In this session, you learned:
- Why traditional prompt-based generation is insufficient for conversations
- How Chat Completion APIs structure interactions using **System**, **User**, and **Assistant** roles
- The importance of the **System Prompt**
- How LLMs generate responses token by token
- Decoding strategies such as **Greedy**, **Top-k**, and **Top-p Sampling**
- Why LLMs do **not** have true memory
- How prompt history creates the illusion of memory
- What a **Context Window** is and why it matters
- Practical **Context Management Strategies** for long conversations
- How these strategies also reduce **API costs**
- How to migrate applications between **OpenAI** and **Gemini** using OpenAI-compatible APIs

With these concepts, you are now well-equipped to design and build robust, scalable, and production-ready conversational AI applications.
