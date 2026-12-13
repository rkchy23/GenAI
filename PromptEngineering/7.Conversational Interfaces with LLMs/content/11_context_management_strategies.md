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

# Part 10: Context Management Strategies

---

# Introduction

In the previous section, we learned about the **Context Window**. Every Large Language Model (LLM) has a limit on the amount of information it can process in a single request. As conversations grow longer, we face an important challenge:
> **How do we preserve important information without exceeding the model's context window?**

Imagine you're building a customer support chatbot, an AI tutor, a travel assistant, a coding assistant, or a healthcare chatbot. After hundreds of messages, sending the entire conversation with every request becomes:
- Expensive
- Slow
- Inefficient
- Sometimes impossible

This is where **Context Management Strategies** become essential.

---

# What is Context Management?

Context Management is the process of deciding:
- What information should be kept
- What information should be removed
- What information should be summarized
- What information should be prioritized

before sending a request to the LLM. The objective is simple:
> **Provide the model with the most useful context while staying within the token limit.**

---

# Why Context Management Matters

Without proper context management:
- Conversations become expensive
- Important information gets lost
- The model repeats itself
- Responses become inconsistent
- Earlier instructions disappear

Good context management solves all these problems.

---

# Three Primary Context Management Strategies

Most production AI systems use one or more of these techniques:
1. Summarization
2. Truncation
3. Prioritization

Many enterprise applications combine all three.

---

# Strategy 1: Summarization

## What is Summarization?
Instead of sending every previous message, we create a concise summary of older conversations. The summary captures the important information while removing unnecessary details.

---

# Real-World Analogy

Imagine your teammate joins a project after three months. Would you send 200 Slack messages, 50 meeting recordings, and 30 emails? Probably not. Instead, you'd say: "We completed the UI, selected React and Firebase, launched Version 1.2, and are now working on analytics."

That's summarization.

---

# Applying the Same Idea to LLMs

Instead of sending:
```text
User: I want to visit Goa.
Assistant: Great!
User: I'll travel for three days.
Assistant: Okay.
User: I'm going with my partner.
Assistant: Wonderful.
User: I like beaches.
Assistant: Great.
```

We summarize it as:
```text
Conversation Summary:
The user is planning a 3-day couple's trip to Goa and prefers beach destinations.
```
The model now receives a much shorter prompt.

---

# Visual Representation

```text
Long Conversation ➔ Summarize ➔ Short Summary ➔ LLM
```

---

# Benefits
- ✔ Saves tokens
- ✔ Preserves important context
- ✔ Improves scalability
- ✔ Faster responses
- ✔ Lower API costs

---

# Caution

A poor summary may remove important details. For example, instead of:
```text
User has a peanut allergy.
```
a weak summary might simply say:
```text
User discussed food.
```
Critical information is lost. Always summarize carefully.

---

# Strategy 2: Truncation

## What is Truncation?
Truncation simply removes the oldest messages from the conversation. Only the most recent messages are retained.

---

# Real-World Analogy

Imagine opening WhatsApp. When replying, you usually look only at the last few messages. You don't scroll back six months. Similarly, the LLM often only needs recent conversation.

---

# Example

Conversation:
```text
Message 1
Message 2
Message 3
...
Message 30
```

After truncation:
```text
Message 24
Message 25
Message 26
...
Message 30
```
Older messages are discarded.

---

# Visual Representation

```text
Conversation ➔ Remove Old Messages ➔ Recent Messages ➔ LLM
```

---

# Benefits
- ✔ Easy to implement
- ✔ Fast
- ✔ Reduces token usage
- ✔ Prevents context overflow

---

# Disadvantages

Important information may disappear.

Example:
Earlier message:
```text
My favorite programming language is Python.
```
Thirty messages later:
```text
Which framework should I learn?
```
If the earlier message was removed, the assistant loses important context.

---

# When Should You Use Truncation?

Truncation works well when:
- Recent conversation is more important
- Older information is no longer relevant
- Short customer support chats
- FAQ bots

---

# Strategy 3: Prioritization

## What is Prioritization?
Not every message is equally important. Prioritization means selecting only the most valuable information. Think of it as filtering.

---

# Real-World Analogy

Imagine you're preparing a briefing for a CEO. Would you include office jokes, lunch discussions, and casual greetings? No. Instead, you'd include revenue numbers, risks, decisions, and action items. The same idea applies to LLMs.

---

# Example

Conversation:
```text
Hello!
How are you?
I feel dizzy every morning.
I watched a movie yesterday.
Should I visit a doctor?
```

Instead of sending everything, send:
```text
User feels dizzy every morning. Should they visit a doctor?
```
The irrelevant messages are removed.

---

# Benefits
- ✔ High-quality prompts
- ✔ Lower token usage
- ✔ Better responses
- ✔ Faster inference

---

# Prioritization Methods

There are two common approaches:
1. Rule-Based Categorization
2. Embedding-Based Relevance Scoring

---

# Method 1: Rule-Based Categorization

The application decides what information is important.

Example rules:
Keep:
- User preferences
- Constraints
- Requirements
- API keys
- Business rules

Remove:
- Greetings
- Small talk
- Thank-you messages
- Emojis
- Repeated confirmations

Example Input:
```text
Hi
Good Morning
I need a FastAPI CRUD API.
Thanks!
Bye.
```
Output:
```text
User needs a FastAPI CRUD API.
```

## Advantages
- ✔ Simple
- ✔ Predictable
- ✔ Easy to implement

## Disadvantages
Hardcoded rules don't scale well. They struggle with complex conversations, multiple domains, and changing requirements.

---

# Method 2: Embedding-Based Relevance Scoring

Instead of writing rules, AI determines which messages are most relevant. This approach uses **Embeddings**.

## What Are Embeddings?
Embeddings convert text into numerical vectors. Messages with similar meanings have similar vectors. The system compares:
```text
Current Question ➔ Embedding Search ➔ Similarity Score ➔ Most Relevant Messages
```

## Example
Conversation:
```
Message 1: User likes Python.
Message 2: User enjoys cricket.
Message 3: User is building a FastAPI project.
```
Current Question:
```text
How should I structure my API?
```
Embedding search identifies "User is building a FastAPI project." The cricket conversation is ignored.

---

# Visual Representation

```text
All Messages ➔ Embedding Model ➔ Similarity Search ➔ Relevant Messages ➔ LLM
```

## Advantages
- ✔ Automatic
- ✔ No manual rules
- ✔ Semantic understanding
- ✔ Better retrieval
- ✔ Scales well

## Disadvantages
- Additional infrastructure
- Embedding generation cost
- Slightly more complex architecture

---

# Comparison of Context Management Strategies

| Strategy | Best For | Advantages | Limitations |
|---|---|---|---|
| Summarization | Long conversations | Saves tokens while preserving meaning | May lose fine details |
| Truncation | Recent conversations | Simple and fast | Older context is lost |
| Prioritization | Complex applications | Keeps only important information | Requires good filtering logic |

---

# Combining Strategies

Production AI systems rarely rely on a single strategy. Instead, they combine multiple techniques.

Example workflow:
```text
Conversation ➔ Remove Small Talk ➔ Summarize Older Messages ➔ Retrieve Relevant Context ➔ Send Recent Messages ➔ LLM
```
This approach provides the best balance between cost, performance, and context quality.

---

# Real-World Example

Suppose you're building an AI travel assistant. The user has had a conversation with 120 messages. Instead of sending all 120 messages:

**Keep:** Destination, budget, travel dates, hotel preferences.
**Summarize:** Earlier itinerary discussions.
**Remove:** Greetings, thank-you messages, casual conversation.

Final prompt becomes:
```text
Summary:
User is planning a 5-day Goa trip in December.
Budget: ₹50,000.
Prefers beach resorts and vegetarian restaurants.

Current Question:
Can you recommend activities for Day 3?
```
This prompt is much smaller but retains all important context.

---

# Best Practices
- ✔ Keep system prompts.
- ✔ Preserve user preferences.
- ✔ Remove repetitive messages.
- ✔ Summarize older conversations.
- ✔ Retrieve only relevant information.
- ✔ Monitor token usage.
- ✔ Combine multiple strategies.

---

# Interview Questions

### 1. What is Context Management?
Context Management is the process of selecting, summarizing, and organizing information before sending it to an LLM.

### 2. Why is Context Management necessary?
Because LLMs have limited context windows. Without context management, token limits are exceeded, costs increase, and important information is lost.

### 3. What are the three primary Context Management Strategies?
- Summarization
- Truncation
- Prioritization

### 4. What is the difference between Summarization and Truncation?
**Summarization** compresses older conversations while preserving meaning. **Truncation** simply removes older messages.

### 5. What is Embedding-Based Relevance Scoring?
It uses vector embeddings to identify and retrieve the most semantically relevant messages instead of relying on manual filtering rules.

---

# Key Takeaways
- Every LLM has a limited Context Window.
- Context Management ensures the model receives the most relevant information.
- Summarization compresses conversation while preserving intent.
- Truncation removes older messages.
- Prioritization keeps only the highest-value information.
- Embedding-based retrieval enables intelligent context selection.
- Production AI systems typically combine multiple strategies for optimal performance.

---

# What's Next?

In **Part 11**, we'll explore **Cost Management Strategies** and learn how effective context management not only improves model performance but also significantly reduces API costs. We'll also see how Google's Gemini SDK now supports **OpenAI-compatible APIs**, allowing developers to switch between GPT and Gemini with minimal code changes.
