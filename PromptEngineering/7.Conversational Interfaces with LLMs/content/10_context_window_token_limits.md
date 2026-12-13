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

# Part 9: Context Window — How Much Can an LLM Remember?

---

# Introduction

In the previous sections, we learned that Large Language Models (LLMs) do **not** have permanent memory. Instead, every API request contains the previous conversation, allowing the model to generate context-aware responses.

This raises an important question:
> **If every conversation is sent back to the model, how much of it can the model actually read?**

Can we send 10 messages? 100 messages? An entire book? A complete source code repository? The answer depends on one of the most important concepts in LLMs:
> **The Context Window**

Understanding the Context Window is essential for building scalable AI applications.

---

# A Simple Analogy: The Whiteboard

Imagine you and your friend are communicating through a whiteboard. You write a message. Your friend reads it and writes a reply. Then you write another message. The conversation continues.

However, the whiteboard has limited space. Eventually, new messages replace older ones:

```
-----------------------------------------
Message 7
Message 8
Message 9
Message 10
-----------------------------------------
```

Messages 1–6 are no longer visible. Now suppose you ask: "Do you remember what I asked at the beginning?" Your friend replies: "I can't see it anymore. Please remind me."

This is exactly how a Large Language Model works.

---

# What Is a Context Window?

A **Context Window** is the maximum amount of information (measured in tokens) that a language model can process in a single request. It includes **everything** sent to the model:
- System messages
- User messages
- Assistant messages
- Code
- Documents
- Formatting
- Punctuation
- Spaces

Everything consumes tokens.

---

## Definition
> A Context Window is the maximum number of tokens an LLM can "see" and reason over during one inference request.

---

# Visual Representation

```text
Entire Conversation 
        │
        ▼
 Context Window
┌────────────────────────────┐
│ System Message             │
│ User Message               │
│ Assistant Reply            │
│ User Message               │
│ Assistant Reply            │
│ User Message               │
└────────────────────────────┘
        │
        ▼
   Language Model 
        │
        ▼
    Response
```
Only the content inside the window is visible to the model.

---

# What Are Tokens?

Before understanding Context Windows, we need to understand **tokens**. LLMs do not process words; they process tokens.

Example Sentence:
```text
ChatGPT is amazing.
```
Possible tokens:
```
Chat
GPT
is
amazing
.
```

Another example:
```text
FastAPI is awesome.
```
Possible tokens:
```
Fast
API
is
awesome
.
```
Different models tokenize text differently, but the basic concept remains the same.

---

# Everything Consumes Tokens

Many developers assume only the user's message counts. Actually, all of these consume tokens:
- System instructions
- User messages
- Assistant responses
- Code
- JSON
- Markdown
- Spaces
- Punctuation

Example:
```text
You are a helpful assistant.
```
Even this instruction occupies tokens.

---

# What Happens When the Context Window Is Full?

Suppose a model supports `8,000 tokens`. Now imagine your prompt contains `9,500 tokens`. The model cannot process everything. Older parts of the conversation are removed. This is why long conversations sometimes appear to "forget" earlier information.

---

# Example

Imagine this conversation:
```text
User: My favorite language is Python.
Assistant: Great!
...
(Several hundred messages later)
User: What's my favorite language?
```
If the first message has already fallen outside the context window, the model cannot answer correctly. It may respond: "I'm sorry. Could you remind me?" The model isn't broken; it simply cannot "see" the earlier message anymore.

---

# Does This Mean the Model Has Memory?

No. The Context Window is **not memory**. Think of it as a temporary reading area. The model reads the current window once, generates a response, and then forgets everything.

---

# Memory vs Context Window

| Memory | Context Window |
|---|---|
| Permanent | Temporary |
| Stores information | Only reads current input |
| Exists after conversation | Disappears after response |
| Human brain | Temporary reading space |

---

# Analogy: Reading a Scroll

Imagine someone hands you a scroll. You read the entire scroll, answer a question, and then the scroll is taken away. The next time someone asks another question, they must hand you the scroll again. That is exactly how an LLM works.

---

# Why Context Window Matters

The Context Window directly affects conversation length, document summarization, code analysis, AI agents, chatbots, and RAG systems. Larger context windows allow the model to process much more information in a single request.

Example:
Suppose you're analyzing a 300-page PDF, a GitHub repository, a legal contract, or medical records. A larger context window allows the model to process more of this information at once.

---

# Context Window Sizes of Popular Models

The table below shows approximate maximum context windows for several popular language models.

| Model | Maximum Context Window |
|---|---:|
| GPT-3.5 Turbo | 16,000 tokens |
| GPT-4 (Standard) | 8,192 tokens |
| GPT-4 (32K Variant) | 32,768 tokens |
| GPT-4 Turbo | 128,000 tokens |
| GPT-4o | 128,000 tokens |
| Gemini 1.5 Pro | 128,000 tokens (up to 1M in some versions) |
| Gemini 2.0 / 2.5 Pro | 1,000,000 tokens |
| Claude 3.5 Sonnet | 200,000 tokens |
| Llama 3 | 1,000,000+ tokens |

> [!NOTE]
> Context window sizes evolve over time as providers release newer models.

---

# Why Larger Context Windows Are Useful

Large context windows make it possible to process entire books, large PDF documents, long conversations, multiple source code files, research papers, and legal documents without splitting them into smaller pieces.

## Benefits of Large Context Windows
- ✔ Long conversations
- ✔ Better reasoning
- ✔ Less context loss
- ✔ Fewer summarization steps
- ✔ Improved document understanding
- ✔ Better coding assistants

## Challenges of Large Context Windows
Even though larger context windows are powerful, they also introduce trade-offs:
- Higher API cost
- Increased latency
- Larger prompts
- More tokens to process

Just because a model **can** process one million tokens doesn't always mean it **should**.

---

# Small Context Windows

Models with smaller context windows require more careful prompt engineering. As conversations become longer, developers must decide what should stay, what should be removed, and what should be summarized.

Example:
Suppose your chatbot has handled 80 messages. Should all 80 be sent again? Probably not. Instead, developers typically send recent conversation, user preferences, and important facts. Older, less relevant information is removed.

---

# Large vs Small Context Windows

| Large Context Window | Small Context Window |
|---|---|
| Handles long documents | Better for short conversations |
| Less summarization required | Requires careful prompt management |
| Better long-term context | Older messages are removed sooner |
| Higher token cost | Lower token cost |

---

# Real-World Example

Imagine you're building a customer support chatbot.
Conversation begins:
```text
Customer: My internet is slow.
```
Thirty minutes later:
```text
Customer: Can you also check my billing?
```
If the first complaint has already fallen outside the context window, the assistant may ask: "Could you explain your issue again?" Not because it forgot, but because the original message is no longer inside the Context Window.

---

# Why Context Management Becomes Important

Once conversations become long, developers must manage the Context Window carefully. Typical questions include:
- Which messages should remain?
- Which messages can be removed?
- Which messages should be summarized?

These techniques are called **Context Management Strategies**. We'll explore them in the next section.

---

# Best Practices
- ✔ Keep important system prompts.
- ✔ Keep user preferences.
- ✔ Keep recent messages.
- ✔ Remove irrelevant conversation.
- ✔ Monitor token usage.
- ✔ Summarize long conversations.
- ✔ Stay within the model's context limit.

---

# Interview Questions

### 1. What is a Context Window?
A Context Window is the maximum number of tokens a language model can process in a single request.

### 2. Is a Context Window the same as memory?
No. A Context Window is temporary. It only contains the information sent with the current request.

### 3. What happens if the Context Window limit is exceeded?
Older messages are removed or ignored because the model cannot process more tokens than its maximum limit.

### 4. Why do long conversations sometimes appear to lose context?
Earlier messages fall outside the Context Window, so the model can no longer "see" them.

### 5. Why are larger Context Windows useful?
They allow models to process longer conversations, large documents, bigger codebases, and more contextual information without splitting the input.

---

# Key Takeaways
- A Context Window defines how much information an LLM can process in one request.
- Context Windows are measured in **tokens**, not words.
- Everything in the prompt consumes tokens.
- The Context Window is **not** memory.
- When the Context Window becomes full, older messages are no longer visible to the model.
- Larger Context Windows enable better long-document reasoning but typically increase cost and latency.
- Efficient Context Management is essential for production AI systems.

---

# What's Next?

In **Part 10**, we'll explore **Context Management Strategies**, including summarization, truncation, prioritization, and embedding-based relevance scoring. These techniques help build scalable, cost-efficient, and context-aware AI applications while staying within the model's Context Window.
