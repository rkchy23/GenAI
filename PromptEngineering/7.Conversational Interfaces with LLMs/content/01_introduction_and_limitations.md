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

## Objective

By the end of this session, students will be able to:
- Understand the limitations of traditional prompt-based generation in multi-turn conversations, including:
  - Lack of memory
  - Lack of role awareness
  - Lack of behavioral control
- Explain the structure and components of Chat Completion APIs, including the roles of:
  - System messages
  - User messages
  - Assistant messages
- Demonstrate how to use the **system message** to guide assistant behavior throughout a conversation while maintaining consistent tone, style, or domain expertise.
- Describe how Chat Completion works internally and explain why Large Language Models (LLMs) do not possess real memory but instead rely on prompt engineering and structured message history.
- Apply effective context management strategies such as:
  - Summarization
  - Truncation
  - Prioritization
  to maintain relevant conversations within the model's context window.

---

# Introduction

In previous sessions, our interaction with language models followed a simple **Prompt → Response** workflow. The process looked like this:

1. Write a prompt
   ```
   Summarize the following paragraph...
   ```
2. Send the prompt to the language model.
3. Receive a one-time response.
4. If another question was asked, manually include previous conversation in the new prompt.

This approach works well for **single-turn tasks**. However, it becomes increasingly difficult when building:
- Chatbots
- Virtual Assistants
- Customer Support Agents
- AI Tutors
- Personal Assistants

---

# Why Text Generation Falls Short in Conversations

Traditional prompt-based generation is excellent for one-off requests. But conversations require the AI to:
- Remember previous messages
- Understand who said what
- Maintain consistent behavior
- Continue naturally across multiple turns

Let's understand the problems through a simple example.

---

# Example: Simple Movie Chatbot

### User
> Who directed Inception?

### Chatbot
> Christopher Nolan.

This works perfectly. Now let's continue the conversation.

---

# 1. No Built-in Memory

### Conversation
**User**
> Who directed Inception?

**Assistant**
> Christopher Nolan.

**User**
> What other movies did he direct?

**Assistant**
> I'm sorry. Could you tell me who "he" refers to?

---

## Problem
The chatbot has **no memory**. It doesn't remember that:
```
he = Christopher Nolan
```
Every API call is treated as an entirely new request. The model has no idea what happened earlier unless you explicitly tell it.

---

## Why?
Language models do **not** store previous conversations internally. Each request is independent.

---

# 2. Manual Context Stitching

To make the chatbot "remember," developers have to manually include previous conversation. Instead of sending:
```
What other movies did he direct?
```
We must send:
```
User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```

Now the model can answer:
```
Christopher Nolan also directed:
- Interstellar
- The Dark Knight
- Dunkirk
- Memento
```

---

## Problem
This process is called **Manual Context Stitching**. Developers manually append previous conversation to every request.

---

## Challenges

### Longer Prompts
Each new message increases prompt length.
Example:
```
Turn 1 → 20 tokens
Turn 20 → 1500 tokens
Turn 50 → 5000 tokens
```
Long prompts mean:
- Higher latency
- Higher API cost
- More processing time

### Repetition
Copying previous conversation repeatedly can introduce:
- Duplicate information
- Irrelevant messages
- Formatting mistakes

### Developer Burden
Developers must write code that:
- Stores chat history
- Formats history
- Removes unnecessary messages
- Sends updated history every time

### Real-world Analogy
Imagine writing a play where every actor must read the entire script before speaking each line. Clearly impossible.

---

# 3. Lack of Role Awareness

Traditional prompts are simply text.
Example:
```
The user asked:
Who directed Inception?
The assistant responded:
Christopher Nolan.
Now the user asks:
What about Interstellar?
```
The model only sees one large string. It doesn't inherently know:
- Which part belongs to the user
- Which part belongs to itself
- Which part is an instruction

---

## Why Role Awareness Matters
A conversational AI must distinguish between:

### Instructions
```
Act like a movie expert.
```

### User Input
```
Tell me about Interstellar.
```

### Assistant Response
```
Interstellar is a science-fiction film directed by Christopher Nolan.
```
Without roles, everything looks identical. This makes conversations less reliable.

---

# 4. No Native Behavior Control

Suppose we want the chatbot to:
- Always respond politely
- Keep answers short
- Recommend only family-friendly movies

With prompt-based generation, every prompt must include these instructions.
Example:
Prompt 1
```
Respond concisely.
Who directed Inception?
```
Assistant
```
Christopher Nolan.
```
Prompt 2
```
Respond concisely.
What other movies did he direct?
```
Assistant
```
Interstellar
The Dark Knight
Dunkirk
```

---

## Problem
If the instruction is forgotten once:
```
What other movies did he direct?
```
The assistant may suddenly start giving long paragraphs. Behavior becomes inconsistent.

---

# 5. Not Scalable for Real Applications

Imagine building:
- Netflix Support Bot
- Amazon Customer Service
- Banking Assistant
- Insurance Helpdesk
- Enterprise AI Assistant

Each conversation could contain hundreds of messages. Manually managing every message becomes extremely difficult.

---

## Problems
- Massive prompts
- Increasing API costs
- Slow responses
- Hard-to-maintain code
- Poor user experience

---

## Real-world Analogy
Imagine calling customer support. Every time you call:
- A brand-new agent answers.
- They know nothing about your previous issue.
- You repeat your entire story again.

That is exactly how prompt-only systems behave.

---

# Summary of Prompt-Based Limitations

| Limitation | Description |
|---|---|
| No Memory | Model forgets previous conversation |
| Manual Context | Developers manually append history |
| No Role Awareness | User, Assistant, and Instructions are mixed together |
| No Behavior Control | Instructions must be repeated every request |
| Poor Scalability | Difficult to build production-grade chat systems |

---

# Why Chat Completion Exists

Chat Completion APIs were introduced to solve these problems. Instead of sending one giant block of text, conversations are represented as structured messages.

Example structure:
```text
System:
You are a helpful movie expert.

User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```
Now the model understands:
- Who is speaking
- Previous conversation
- System instructions
- Context

This enables natural, coherent, multi-turn conversations.

---

# Key Takeaways
- Prompt-based generation is ideal for single-turn tasks.
- Multi-turn conversations require context.
- Traditional prompts have no memory.
- Developers must manually manage conversation history.
- Prompt-only systems lack role awareness.
- Behavior cannot be maintained consistently.
- Prompt-based chat systems do not scale well.
- Chat Completion APIs solve these issues by introducing structured conversational messages.

---

# Next Session Preview

In the next section, we will explore:
- Chat Completion API
- System, User, and Assistant roles
- Conversation history
- How ChatGPT maintains context
- Why LLMs appear to "remember" even though they have no real memory
- Best practices for context management
