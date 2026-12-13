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

# Part 7: It's Not Memory — It's Prompt Engineering Behind the Scenes

---

# Introduction

One of the biggest misconceptions about ChatGPT, Gemini, Claude, and other Large Language Models (LLMs) is that they have memory similar to humans. When we chat with them, they seem to remember:
- Our name
- Previous questions
- Earlier answers
- Conversation context
- Instructions we gave several messages ago

It feels as though the model is remembering everything. But here's the reality:
> **The model does not remember anything.**

The illusion of memory is created entirely through **Prompt Engineering**. Every time we send a new message, our application sends the **entire conversation history** back to the model. The model simply reads everything again and generates the next response.

---

# What Creates the Illusion of Memory?

Many people believe that after asking several questions, the model somehow stores the conversation internally. It doesn't. Instead, every API request contains the complete conversation history. The model receives that history as input and behaves as though it "remembers."

---

# Example

Conversation:
```text
User: My favorite programming language is Python.
Assistant: Python is a great language for AI and backend development.
User: Which framework should I learn?
```

The assistant replies:
```text
Since you like Python, I recommend learning FastAPI or Django.
```
Why? Because the previous conversation was included again in the request. The model did **not** remember it internally.

---

# Prompt Engineering Creates Memory

The application performs this workflow:
```
Conversation History ➔ Build Prompt ➔ Send Entire Prompt ➔ LLM ➔ Generate Next Response
```
The LLM never stores anything. The application is responsible for maintaining the conversation.

---

# 3.1 Text Completion

Let's first understand traditional Text Completion. In Text Completion, every request is completely independent.

Example:
Prompt:
```text
The tallest mountain in the world is
```
Model:
```text
Mount Everest.
```
The response is correct because the prompt contains enough information.

---

# Follow-up Question

Now suppose we ask another question.

Prompt:
```text
How tall is it?
```

Possible response:
```text
I'm not sure what "it" refers to. Could you clarify?
```

---

# Why Did This Happen?

Because this is an entirely new prompt. The model never saw:
```text
The tallest mountain in the world is Mount Everest.
```
Therefore, it cannot determine what "it" means.

---

# Problem with Text Completion

Every prompt starts from zero:
```
Prompt 1 ➔ Response
Prompt 2 ➔ Response
Prompt 3 ➔ Response
```
There is no relationship between prompts. Every request is independent.

---

# Manual Context Stitching

Developers often solved this by manually combining previous conversations. Instead of sending:
```text
How tall is it?
```
they send:
```text
The tallest mountain in the world is Mount Everest.

How tall is it?
```
Now the model responds correctly. However, this approach quickly becomes difficult for long conversations.

---

# Why Manual Context Stitching Is Difficult

As conversations grow, developers must continually:
- Store previous messages
- Format prompts
- Remove unnecessary text
- Avoid token overflow

The larger the conversation, the larger the prompt becomes.

---

# Chat Completion Solves This Problem

Instead of manually building prompts, Chat Completion uses structured messages. Instead of:
```text
The tallest mountain...
How tall is it?
```
we send:
```text
System:
You are a geography expert.

User:
The tallest mountain in the world is?

Assistant:
Mount Everest.

User:
How tall is it?
```
The conversation becomes structured and easier to manage.

---

# 3.2 Chat Completion

Although Chat Completion feels very different, internally it is still prompt-based generation. The only difference is: instead of sending one text prompt, we send a **structured list of messages**.

---

# What Is Sent to the Model?

Every request contains system messages, user messages, and assistant messages.

Example:
```json
[
  {
    "role": "system",
    "content": "You are a friendly assistant."
  },
  {
    "role": "user",
    "content": "What is the capital of Japan?"
  },
  {
    "role": "assistant",
    "content": "Tokyo."
  },
  {
    "role": "user",
    "content": "Give me three facts about it."
  }
]
```
Notice that the assistant's previous reply is also included.

---

# Why Include Previous Assistant Messages?

Because they provide context. Without them, the model would not know:
- What it previously answered
- The conversation flow
- The assistant's earlier explanations

---

# Chat Completion Is Still Prompt Engineering

Many people think Chat Completion has memory. Actually, every request becomes one large prompt. Internally, it looks something like this:
```text
System:
You are a friendly assistant.

User:
What is the capital of Japan?

Assistant:
Tokyo.

User:
Give me three facts about it.
```
The model simply reads this prompt and predicts the next response.

---

# Behind-the-Scenes Journey

Let's follow a complete Chat Completion request:
```
Application ➔ Message List ➔ Prompt Formatter ➔ Flatten Prompt ➔ Tokenizer ➔ Large Language Model ➔ Generated Tokens ➔ Readable Text ➔ Assistant Response
```
Every Chat Completion request follows this pipeline.

---

# Step 1: Your Application
Everything starts in your application.
Example:
```python
response = model.generate_content(messages)
```
Your code prepares message history, model name, temperature, max tokens, and other settings.

---

# Step 2: Structured Messages
Messages are organized using roles:
- **System:** Controls assistant behavior
- **User:** User input
- **Assistant:** Previous responses

Example:
```json
[
 {
   "role": "system",
   "content": "You are a concise assistant."
 },
 {
   "role": "user",
   "content": "What is the capital of Japan?"
 },
 {
   "role": "assistant",
   "content": "Tokyo."
 },
 {
   "role": "user",
   "content": "Give me three facts."
 }
]
```

---

# Step 3: Prompt Formatter
The SDK converts these structured messages into one large prompt:
```text
System:
You are a concise assistant.

User:
What is the capital of Japan?

Assistant:
Tokyo.

User:
Give me three facts.
```
The LLM never receives JSON. It receives plain text.

---

# Why Is Formatting Necessary?
Because language models are trained to process sequences of tokens, not Python objects or JSON structures. The SDK performs this conversion automatically.

---

# Step 4: Final Prompt
The entire conversation becomes one continuous prompt (System ➔ User ➔ Assistant ➔ User). Every request repeats this process; nothing is remembered internally.

---

# Step 5: API Request
The application sends an HTTPS request (POST ➔ Gemini API ➔ LLM Server). The request typically includes the prompt, authentication key, model name, temperature, Top-$p$, and maximum tokens.

---

# Step 6: The LLM Generates a Response
The language model receives the complete prompt. It processes system instructions, previous user messages, and previous assistant messages, then predicts the next token—one token at a time.

---

# Black Box View
```
Prompt ➔ LLM ➔ Response
```
Internally, the model has no memory. It simply processes the prompt it receives.

---

# Step 7: Generated Tokens
The LLM generates tokens such as:
```
Sure ➔ Here ➔ are ➔ three ➔ facts ➔ about ➔ Tokyo ➔ ...
```
These tokens are later decoded into readable text.

---

# Step 8: Wrap Assistant Response
The SDK converts the generated response back into a message object:
```json
{
  "role": "assistant",
  "content": "Sure! Here are three facts about Tokyo..."
}
```
This allows the conversation to continue.

---

# Step 9: Return the Response
Finally, the application receives the assistant message. Now it can display it, save it, add it to chat history, and use it in the next request.

---

# Complete Architecture

```text
User
  │
  ▼
Application
  │
Build Message List
  │
Flatten Prompt
  │
Tokenizer
  │
LLM
  │
Generate Tokens
  │
Decode Tokens
  │
Assistant Message
  │
Store Conversation
  │
Display Response
```

---

# The Biggest Misconception

People often think ChatGPT remembers previous messages. Actually, the application sends previous messages every time, and the model simply reads them again.

---

# Memory vs Prompt Engineering

| Real Memory | Prompt Engineering |
|---|---|
| Stores information permanently | Sends previous messages again |
| Learns over time | Doesn't learn during conversation |
| Internal state changes | No internal state changes |
| Human brain | Chat Completion APIs |

---

# Key Takeaways
- LLMs do **not** have built-in memory.
- The illusion of memory is created through prompt engineering.
- Chat Completion sends the entire conversation history with every request.
- Every request includes system messages, user messages, and assistant messages.
- The SDK converts structured messages into a single prompt before sending it to the model.
- The LLM processes only the prompt it receives and generates the next response token by token.
- Conversation history is stored by the application—not by the language model.

---

# What's Next?

In **Part 8**, we'll move from theory to practice. You'll learn how to build a real multi-turn chatbot using the **Google Gemini SDK**, including:
- Creating a Gemini client
- Starting a chat session
- Sending multiple messages
- Viewing conversation history
- Understanding how context is maintained in practice
