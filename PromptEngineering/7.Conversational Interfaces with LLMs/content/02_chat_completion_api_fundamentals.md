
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

# Part 1: Chat Completion API Fundamentals

---

# 1. Chat Completion API

In real-world conversations, communication is much more than asking isolated questions and receiving isolated answers. Every conversation is:
- Dynamic
- Context-aware
- Role-driven
- Continuous

When you talk to a teacher, customer support executive, or a friend, you naturally expect them to:
- Remember what was discussed earlier.
- Respond according to the conversation.
- Maintain a consistent tone.
- Understand who is speaking.

Traditional prompt-based interaction with Large Language Models (LLMs) cannot naturally provide these capabilities because every prompt is treated independently. This limitation led to the introduction of **Chat Completion APIs**.

---

# What is Chat Completion?

A **Chat Completion API** is a structured way of interacting with a language model where the conversation is represented as a sequence of messages instead of one long prompt. Rather than sending plain text, we send a list of messages where every message has:
- a **role**
- some **content**

The model processes the entire conversation and generates the next assistant message.

---

## Definition
> Chat Completion is the process of providing a structured conversation history (system, user, and assistant messages) to a language model so that it can generate the next assistant response while maintaining conversational context.

---

# Why Do We Need Chat Completion?

Raw language models such as GPT, Gemini, Claude, and Llama are fundamentally **text generation models**. Their primary task is simple:
> Predict the next token based on the tokens they have already seen.

They were **not originally trained as chatbots**. Chat Completion acts as a conversational layer on top of these text generation models. It transforms a general-purpose language model into a:
- Chatbot
- Virtual Assistant
- AI Tutor
- Coding Assistant
- Customer Support Agent

---

# Two Major Responsibilities of Chat Completion

A Chat Completion API performs two important tasks.

## 1. Formatting Conversation History
It converts structured conversation messages into a format that the language model understands internally. Instead of this:
```
Who directed Inception?
```
it internally prepares something like:
```
System:
You are a helpful movie expert.

User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```
The model now receives the complete conversational context.

## 2. Generating the Next Response
Once the conversation history has been prepared, the language model predicts the next assistant message.

Example:
Input:
```
System:
You are a helpful movie expert.

User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```

Output:
```
Christopher Nolan also directed:
- Interstellar
- Dunkirk
- The Dark Knight
- Memento
```
This generated text is called the **chat completion**.

---

# Traditional Prompt vs Chat Completion

## Traditional Prompt
```
Prompt
Who directed Inception?
```
↓
```
Assistant
Christopher Nolan.
```
Next question:
```
What other movies did he direct?
```
The model has forgotten everything.

---

## Chat Completion
Conversation History:
```
System:
You are a movie expert.

User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```
↓
```
Assistant
Christopher Nolan also directed:
- Interstellar
- Dunkirk
- Memento
```
The conversation continues naturally.

---

# Advantages of Chat Completion

Using Chat Completion gives our application several powerful capabilities.

## 1. Maintains Context
The model receives previous conversation history. It can answer follow-up questions naturally.

Example:
```
User:
Who directed Inception?

Assistant:
Christopher Nolan.

User:
What other movies did he direct?
```
The assistant understands that **he** refers to Christopher Nolan.

## 2. Separates Different Speakers
Every message explicitly identifies who is speaking. Instead of guessing, the model knows:
- System Instruction
- User Question
- Assistant Response

## 3. Controls Assistant Behavior
Developers can define personality, tone, domain expertise, formatting style, and restrictions using a **System Message**.

## 4. Enables Multi-turn Conversations
Instead of isolated prompts, the model can participate in an ongoing conversation.

Example:
```
User:
Recommend a laptop.

Assistant:
What is your budget?

User:
Around ₹70,000.

Assistant:
I recommend the Lenovo LOQ...
```
Every response builds upon previous messages.

---

# Thinking Like a Real Conversation

Human conversations naturally have several characteristics:

### Turn Taking
One person speaks, the other listens, then replies.

Example:
```
Teacher:
What is Newton's First Law?

Student:
It states that an object remains at rest or in uniform motion unless acted upon by an external force.
```

### Memory
People remember previous discussion.

Example:
```
Teacher:
Who discovered gravity?

Student:
Isaac Newton.

Teacher:
When was he born?
```
The teacher doesn't repeat "Who is 'he'?" because both participants remember the earlier conversation.

### Role Awareness
Every participant has a different responsibility. For example:
- **Teacher:** Explains concepts.
- **Student:** Asks questions.
- **Principal:** Sets school rules.

Each role changes how communication happens.

### Consistent Tone
A teacher usually remains professional. A friend remains casual. A customer support executive remains polite. The tone remains consistent throughout the conversation.

---

# Chat Completion Brings Human Conversation to LLMs

Chat Completion introduces these same characteristics into AI conversations. Every message contains:
- Speaker identity
- Conversation order
- Previous context
- Behavioral guidance

This makes interactions feel much more natural.

---

# Under the Hood

Instead of sending one long paragraph, we send structured messages. Conceptually, it looks like this:
```text
Conversation → Message List → Language Model → Assistant Response
```
Each message contains two essential pieces of information:
1. Role
2. Content

These two fields form the foundation of every Chat Completion conversation. We'll explore them next.

---

# Every Chat Message Has Two Essential Ingredients

Every message in Chat Completion consists of only two fields:
```json
{
    "role": "...",
    "content": "..."
}
```
Regardless of who is speaking, every message contains these two keys.

---

# 1. Role

The **role** identifies **who is speaking**. Think of a real conversation in a classroom:
- **Student:** "Can you explain photosynthesis?"
- **Teacher:** "Certainly. Let's understand it step by step."
- **Principal:** "Please keep explanations simple and concise."

Although all three people are speaking, their responsibilities are different. The **role** captures exactly this information. It tells the language model:
- Who is speaking
- Why they are speaking
- How the message should be interpreted

---

# Why Roles Matter

Without roles, the conversation becomes ambiguous.

Example:
```
Explain photosynthesis.
Sure.
Use simple language.
```
Who asked the question? Who answered? Who gave the instruction? The model cannot reliably distinguish these.

With roles:
```
System: Use simple language.
User: Explain photosynthesis.
Assistant: Photosynthesis is the process by which plants prepare their own food using sunlight, water, and carbon dioxide.
```
Everything becomes clear.

---

# 2. Content

The **content** field contains the actual message. It is simply the text spoken by the corresponding role.

Examples of content include:
- **Question:** "What is Machine Learning?"
- **Command:** "Write a Python program to reverse a string."
- **Reply:** "Here is a Python implementation..."
- **Instruction:** "Always answer in bullet points."

The role tells **who is speaking**. The content tells **what is being said**.

---

# Example Conversation Structure

```text
System:
You are a helpful travel planner.

User:
Suggest a 3-day itinerary for Goa.

Assistant:
Day 1: Explore Calangute and Baga Beach.
Day 2: Visit Aguada Fort and Chapora Fort.
Day 3: Relax at Morjim Beach and explore Panjim.

User:
Can you recommend a couple-friendly resort near Morjim?
```

Notice that every message has a speaker (Role) and a message (Content). Together, they form a complete conversation.

---

# Key Takeaways
- Chat Completion transforms text generation into structured conversations.
- It allows models to maintain conversational context.
- Every conversation is represented as a list of messages.
- Each message contains exactly two fields: **role** and **content**.
- Roles help the model identify who is speaking.
- Content contains the actual text of the conversation.
- This structured design enables natural, coherent, and multi-turn interactions.

---

# What's Next?

In the next section, we will explore the three roles used in Chat Completion:
1. **System** – The Invisible Guide
2. **User** – The Human Speaker
3. **Assistant** – The LLM's Voice

We will also learn why the **System Role** is one of the most powerful features of Chat Completion APIs.
