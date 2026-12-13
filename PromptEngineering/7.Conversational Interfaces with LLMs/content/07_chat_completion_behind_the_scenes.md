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

# Part 6: What Happens Behind the Scenes in Chat Completion?

---

# Introduction

In the previous parts, we learned:
- How Large Language Models (LLMs) generate text
- How they predict one token at a time
- Different decoding strategies used to select the next token

Now let's answer an interesting question. Imagine you're using ChatGPT.
You type:
```text
My name is Ninja.
```
ChatGPT replies:
```text
Nice to meet you, Ninja! How can I help you today?
```
Later you ask:
```text
What is my name?
```
ChatGPT immediately replies:
```text
Your name is Ninja.
```
At first glance, it appears that ChatGPT has remembered your name. But did it actually remember? Let's understand everything that happens behind the scenes.

---

# Step 1: User Sends a Message

Suppose the user types:
```text
My name is Ninja.
```
When you press **Enter**, your message does **not** go directly to the language model. Instead, the application (ChatGPT, Gemini, Claude, etc.) first wraps your message into a structured object.

Example:
```json
{
    "role": "user",
    "content": "My name is Ninja."
}
```
Notice something important: the application isn't sending plain text. It is sending a structured **message object**.

---

# Why Wrap Messages?

The model needs to know who is speaking and what is being said. Without roles, everything would become plain text. Instead of:
```text
My name is Ninja.
```
the application sends:
```json
{
    "role": "user",
    "content": "My name is Ninja."
}
```
Now the model clearly knows:
- Speaker = User
- Message = My name is Ninja.

---

# Step 2: The Conversation History Is Maintained

Before sending anything to the LLM, the application maintains a complete list of messages. Initially it may look like this:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  }
]
```
Notice that every conversation is simply a list of message objects.

---

# Why Store Conversation History?

Imagine the conversation continues:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
Without previous messages, the assistant would never know who Ninja is. Therefore, the application stores every message.

---

# Step 3: Message List Is Flattened

Language models don't understand JSON objects. They only understand sequences of tokens. Therefore, before sending the conversation, the application converts all message objects into one continuous text prompt.

Example:
```text
System:
You are a helpful assistant.

User:
My name is Ninja.
```
This is called **Flattening**.

---

# Why Flatten Messages?

The underlying language model is still a text generation model. It does not process JSON internally. Instead, the structured messages are converted into one long prompt. Think of it like converting a table into a paragraph before reading it aloud.

---

# Visual Representation

```text
Message Objects ➔ Flatten Conversation ➔ Single Prompt ➔ LLM
```

---

# Step 4: Tokenization

Now the flattened text reaches the tokenizer. Suppose the prompt is:
```text
User:
My name is Ninja.
```
The tokenizer breaks it into tokens.

Example (illustrative only):
| Text | Token |
|---|---:|
| My | 3798 |
| name | 1715 |
| is | 318 |
| Ninja | 92005 |

The exact numbers vary between models, but the idea remains the same.

---

# Why Tokenization?
LLMs don't process English; they process numbers. Therefore, every token becomes a numerical representation before entering the neural network.

---

# Step 5: The LLM Starts Predicting

Now the language model begins its actual job. It receives the complete token sequence. It then predicts the next token. For example, instead of generating `Nice to meet you, Ninja!` all at once, it predicts:
```
Nice ➔ to ➔ meet ➔ you ➔ , ➔ Ninja ➔ ! ➔ How ➔ can ➔ I ➔ help ➔ you ➔ today ➔ ?
```
Every token is generated independently.

---

# Generation Loop

```text
Input Tokens ➔ Predict Next Token ➔ Append Token ➔ Predict Again ➔ Append ➔ Repeat
```
This continues until:
- End of sentence
- Maximum tokens reached
- Stop sequence found

---

# Step 6: Decode Tokens Back into Text

After generation, the token IDs are converted back into readable text.

Example:
```
[345, 992, 1744, 92...] ➔ Nice to meet you, Ninja!
```
This process is called **Decoding**.

---

# Step 7: Assistant Message Is Added to History

The generated response is wrapped again as another message:
```json
{
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
}
```

The conversation history now becomes:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  },
  {
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
  }
]
```

---

# The Conversation Continues

Now suppose the user asks:
```text
What is my name?
```
The application does **NOT** send only this message. Instead, it sends the **entire conversation**:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  },
  {
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
  },
  {
    "role": "user",
    "content": "What is my name?"
  }
]
```

---

# Why Does ChatGPT Remember?

It doesn't. It simply receives the earlier message again. The model sees:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
Since the earlier information is still present, the model correctly predicts:
```text
Your name is Ninja.
```

---

# The Illusion of Memory

To users, this feels like memory. In reality, the model has **no internal memory**. Every request is independent. The application simply resends the previous conversation.

---

# Does the LLM Store Conversations?

No. After generating a response, the model forgets everything. It keeps:
- No memory
- No chat history
- No user profile
- No previous conversation

It only processes whatever is included in the current request.

---

# Where Is the Memory Actually Stored?

The conversation is stored by the application.
Examples:
- ChatGPT stores chat history in OpenAI's application.
- Gemini stores chat history in Google's application.
- Your chatbot may store history in Redis.
- A FastAPI application may store it in PostgreSQL or MongoDB.

The LLM itself stores nothing.

---

# Architecture Diagram

```text
                User
                  │
                  ▼
          Chat Application
                  │
     Stores Conversation History
                  │
                  ▼
       Creates Message List
                  │
                  ▼
        Flattens Messages
                  │
                  ▼
           Tokenizer
                  │
                  ▼
         Large Language Model
                  │
                  ▼
       Predict Tokens One-by-One
                  │
                  ▼
         Decode Tokens
                  │
                  ▼
      Assistant Response
                  │
                  ▼
  Update Conversation History
```

---

# Why Is Conversation History Important?

Without conversation history, every message would look like this:
User:
```text
What is my name?
```
The model would have no idea who you are. But with history:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
the answer becomes obvious.

---

# Key Insight

The intelligence doesn't come from memory. It comes from **reprocessing the entire conversation** every single time.

---

# Common Misconceptions

### Myth 1: ChatGPT remembers everything forever.
❌ **False.** It only sees the messages included in the current request.

### Myth 2: The LLM stores chat history internally.
❌ **False.** Applications store history. LLMs don't.

### Myth 3: The model learns from every conversation.
❌ **False.** During inference, the model's weights never change. Training and inference are completely different processes.

---

# Interview Questions

### 1. What happens when a user sends a message to ChatGPT?
The application wraps the message into a structured object, adds it to the conversation history, flattens the history into a prompt, tokenizes it, sends it to the LLM, receives generated tokens, decodes them into text, and stores the assistant's response for future turns.

### 2. Why does ChatGPT appear to remember previous messages?
Because the application sends the previous conversation history along with every new request.

### 3. Does an LLM have built-in memory?
No. LLMs are stateless during inference. They only process the input they receive.

### 4. Who stores the conversation history?
The application using the LLM (ChatGPT, Gemini, your FastAPI backend, etc.) stores the conversation history—not the language model itself.

### 5. Why are messages flattened before reaching the model?
Because the underlying LLM processes a sequence of tokens, not structured JSON objects. The application converts the structured conversation into a single prompt before tokenization.

---

# Key Takeaways
- Chat Completion is built on top of standard text generation.
- Every user message is wrapped as a structured object with a **role** and **content**.
- The application maintains the complete conversation history.
- Before reaching the model, the message list is flattened into a single prompt.
- The prompt is tokenized and converted into numerical representations.
- The LLM predicts the response one token at a time.
- Generated tokens are decoded back into readable text.
- The assistant's reply is added to the conversation history.
- The LLM does **not** have real memory; it appears to remember because previous messages are included in every request.

---

# What's Next?

Now that you understand how Chat Completion works internally, the next topic is **Context Management**. You'll learn:
- What is a Context Window?
- Why token limits matter
- How long conversations are managed
- Truncation
- Summarization
- Prioritization
- Building scalable production chatbots
