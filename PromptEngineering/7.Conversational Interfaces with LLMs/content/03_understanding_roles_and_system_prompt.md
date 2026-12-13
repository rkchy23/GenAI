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

# Part 2: Understanding Roles in Chat Completion & The Power of the System Prompt

---

# Recap

In Part 1, we learned that every Chat Completion conversation is made up of a sequence of messages. Each message contains only two fields:
- **role** – Who is speaking
- **content** – What they are saying

We also learned that Chat Completion enables:
- Context-aware conversations
- Multi-turn interactions
- Consistent dialogue
- Better control over assistant behavior

Now let's dive deeper into the **three roles** used in Chat Completion.

---

# 1.1 The Three Roles in Chat Completion

Unlike traditional prompting, Chat Completion provides only **three predefined roles**:
1. **system**
2. **user**
3. **assistant**

Each role has a unique purpose. Understanding these roles is essential because the language model interprets every message differently based on its role.

---

# Role 1: System – The Invisible Guide

The **system** role is the most powerful message in a Chat Completion conversation. Unlike the user or assistant, the system message does not participate directly in the conversation. Instead, it defines **how the assistant should behave** throughout the entire interaction.

Think of it as the **director** behind a movie. The director never appears on the screen, but every actor follows the director's instructions. Similarly, the assistant follows the instructions given in the system message.

---

## Responsibilities of the System Role
A system message can define:
- Personality
- Tone
- Writing style
- Domain expertise
- Response format
- Rules and restrictions

It establishes the assistant's behavior before the first user message is even processed.

---

## Real-World Analogy
Imagine a customer support executive joining a call center. Before handling any customer, the manager gives the following instructions:
- Speak politely.
- Always greet customers by name.
- Keep responses under three sentences.
- Never provide personal opinions.
- Escalate billing issues to Level 2.

The executive doesn't repeat these instructions to every customer. However, every response they give follows these rules. This is exactly how the **system message** works.

---

## Example System Message
```text
System:
You are a helpful travel planner.
Always respond politely.
Keep answers concise.
Suggest budget-friendly options.
```
Now, regardless of the user's questions, the assistant continues following these instructions.

---

# Role 2: User – The Human Speaker

The **user** role represents the person interacting with the AI. Every question, instruction, request, or command entered by the human is sent as a **user message**.

---

## Examples of User Messages

A student asking a question:
```text
Explain Newton's Second Law.
```

A customer requesting support:
```text
My payment failed. Can you help me?
```

A programmer asking for code:
```text
Write a FastAPI endpoint for user login.
```
The assistant interprets every **user** message as something that requires a response.

---

## Real-World Analogy
Think of typing into ChatGPT, Google Gemini, Microsoft Copilot, or Google Assistant. Every message you type becomes a **user message**.

---

# Role 3: Assistant – The LLM's Voice

The **assistant** role represents the responses generated by the language model. Whenever the model answers a question, its reply becomes an **assistant message**.

---

## Example
User:
```text
What is Python?
```
Assistant:
```text
Python is a high-level programming language known for its simplicity and readability.
```
The response above is stored as an **assistant message**.

---

## Important Note
Developers usually **do not create assistant messages manually**. The model generates them automatically. However, previous assistant messages are included in future requests so that the model can maintain conversation context.

---

# Complete Conversation Example
```text
System:
You are a helpful programming tutor.

User:
What is Python?

Assistant:
Python is a beginner-friendly programming language.

User:
Can you show an example?

Assistant:
Sure! Here's a simple program...
```
Notice how each participant has a clearly defined role.

---

# Why Roles Matter

Without roles, the model only sees plain text. For example:
```text
You are a programming tutor.

What is Python?

Python is a programming language.

Can you show an example?
```
Who wrote the instruction? Who asked the question? Who answered? The model cannot reliably distinguish between them.

With roles:
```text
System:
You are a programming tutor.

User:
What is Python?

Assistant:
Python is a programming language.

User:
Can you show an example?
```
Everything becomes clear.

---

# Understanding the Content Field

Now that we understand **who is speaking**, let's focus on **what is being said**. Every message contains a **content** field, which stores the actual text of the message.

---

## Content Can Be

A question:
```text
What is Machine Learning?
```

A command:
```text
Write a Python function to sort a list.
```

A response:
```text
Sure!
Here's an implementation...
```

An instruction:
```text
Always answer in Markdown.
```

---

# Example of a Complete Chat History
```text
System:
You are a helpful travel planner.

User:
Suggest a three-day itinerary for Goa.

Assistant:
Day 1: Visit Calangute Beach.
Day 2: Explore Aguada Fort.
Day 3: Relax at Morjim Beach.

User:
Can you recommend a couple-friendly resort near Morjim?
```
Each message consists of Role and Content. Nothing more.

---

# If User and Assistant Are Enough...

At first glance, it may seem that conversations only require "User asks" and "Assistant answers". So why does Chat Completion include a **system role**?

The answer is simple. Without a system message:
- Every conversation starts with default behavior.
- The assistant has no defined personality.
- Formatting becomes inconsistent.
- Tone changes from response to response.

The system message solves all of these problems.

---

# 1.2 The System Role in Depth

The **system message** is an invisible instruction given to the model before the conversation begins. It tells the assistant:
- How to think
- How to speak
- How to respond
- What rules to follow

Unlike the user message, the system message is never shown as part of the assistant's reply. Instead, it silently influences every response.

---

## Definition
> A system message defines the assistant's personality, tone, expertise, output format, and behavioral rules before any user interaction begins.

---

# Real-World Example

Suppose you hire a customer support executive for a fintech company. Before they answer their first customer, you provide these instructions:
```text
You are a professional and empathetic support executive.
Always greet customers politely.
Never assume information.
Keep responses under three sentences.
Escalate billing issues to Level 2.
```
Every future response follows these rules. The employee doesn't repeat these instructions; they simply follow them. The system prompt works exactly the same way.

---

# Why the System Prompt Matters

The system prompt acts as the **instruction manual** for the assistant. It influences every reply throughout the conversation. Let's understand why it is so important.

---

# 1. It Sets the Initial Mindset

The language model processes messages sequentially. The **first message** is usually the system message, which becomes the foundation for tone, personality, style, and reasoning.

---

### Example
```text
System:
You are a mathematics professor.

User:
Explain derivatives.
```
The assistant immediately answers like a mathematics expert.

Another example:
```text
System:
You are a stand-up comedian.

User:
Explain derivatives.
```
Now the assistant explains the same topic humorously. The user's question didn't change; only the system prompt changed.

---

# 2. Every Response Is Filtered Through the System Prompt

Once the assistant adopts a persona, every reply follows it.

Example:
```text
System:
You are a poetic assistant.
Always answer in rhymes.
```
User:
```text
What is the moon made of?
```
Assistant:
```text
The moon's no cheese, though stories say,
It's rock and dust in shades of gray.
```
Without the system message, the answer would simply be: "The moon is primarily composed of rock and dust." The system prompt acts like a behavioral filter.

---

# 3. It Prevents Generic Responses

Without a system message, the assistant behaves like a general-purpose chatbot. Typical behavior:
- Neutral tone
- Mixed formatting
- General knowledge
- No specialization

This is acceptable for casual questions. However, professional applications require more control.

---

# Example

Without a system prompt:
User:
```text
Summarize this article.
```
Assistant:
Returns five paragraphs, random formatting, and extra commentary.

With a system prompt:
```text
You are a structured assistant.
Always summarize in exactly three bullet points.
Never add commentary.
```
Now every summary follows the required format.

---

# Common System Prompt Examples

## Friendly Assistant
```text
You are a friendly assistant.
Use emojis.
Ask follow-up questions.
Maintain a cheerful tone.
```

## Physics Teacher
```text
You are a knowledgeable high-school physics teacher.
Explain concepts using simple language.
Avoid unnecessary technical jargon.
```

## Poetic Assistant
```text
You are a poetic assistant.
Always answer in rhymes.
```

## Helpful Assistant
```text
You are a helpful and polite assistant.
Answer accurately.
Keep responses concise.
```

## JSON Assistant
```text
Always respond in valid JSON.
Do not include explanations outside the JSON object.
```

---

# Key Takeaways
- Chat Completion uses exactly **three roles**: **System**, **User**, and **Assistant**.
- Every message contains a **role** and a **content** field.
- The **system role** defines the assistant's behavior before the conversation begins.
- The **user role** represents human input.
- The **assistant role** represents the model's generated responses.
- The system prompt acts as an invisible instruction manual that influences every response.
- Proper use of the system message allows developers to build assistants with consistent personality, tone, formatting, and domain expertise.

---

# What's Next?

So far, it looks like the model remembers everything. It answers follow-up questions correctly, maintains tone and personality, and even appears to recall previous messages.

But does the model actually **have memory**? Or is something else happening behind the scenes?

In **Part 3**, we'll explore:
- How Chat Completion works internally
- Why LLMs don't actually have memory
- How message history creates the illusion of memory
- Context windows
- Conversation management strategies such as summarization, truncation, and prioritization
