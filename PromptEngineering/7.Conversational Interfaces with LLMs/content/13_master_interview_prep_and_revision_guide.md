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

# Conversational Interfaces with LLMs: Master Interview Prep & Revision Guide

This master study guide condenses the core concepts from all 12 sessions on building conversational interfaces with Large Language Models (LLMs). It is optimized for **quick revision** and **interview preparation**, featuring hands-on implementation details, architecture diagrams, comparison tables, and a complete Q&A cheatsheet.

---

## 1. Traditional Prompting vs. Chat Completion APIs (Files 1, 2 & 8)

### The Limitations of Traditional Prompting (Single-Turn / Text Completion)
- **Statelessness (No Memory):** LLMs are stateless during inference. Every API call starts with zero context. If a user asks a follow-up (e.g., *"What is its height?"* after asking *"How tall is Mount Everest?"*), the model cannot resolve pronouns or references.
- **Manual Context Stitching:** Developers historically had to manually append past turns into a single string. This leads to:
  - **Latency & Cost:** Prompt size grows quadratically with each turn ($O(N)$ text growth), multiplying costs.
  - **Developer Burden:** Managing state, indexing history, handling token boundaries.
- **Lack of Role Awareness:** Traditional prompt inputs are unstructured blocks. The model cannot naturally distinguish instruction rules from user input or its own previous completions.
- **Inconsistent Behavior:** Instructions (e.g., *"be polite"*) must be repeated in every manual request or the model suffers from behavioral drift.

### Chat Completion API Structural Features
Conversations are structured as an **ordered sequence of message objects**:
```json
{
  "role": "system | user | assistant",
  "content": "Message content here..."
}
```

### Key Advantages
1. **Context Maintenance:** Seamless resolution of pronouns and references.
2. **Explicit Speaker Separation:** Structural roles prevent prompt injection and system instruction confusion.
3. **Persistent Behavioral Control:** Enforced through the `system` message.
4. **Multi-turn Dialogue:** Allows back-and-forth prompts (e.g. slot filling, travel planning).

---

## 2. Conversational Roles & System Prompt Mastery (File 3)

The Chat Completion API provides **three predefined roles** that influence how the model processes the conversation:

```mermaid
graph TD
    System[System Role: The Director - sets rules & persona] --> Assistant[Assistant Role: The Actor - replies based on system guidelines]
    User[User Role: The Audience/Speaker - triggers execution] --> Assistant
```

### The Three Roles

| Role | Entity | Function | Frequency / Injection |
| :--- | :--- | :--- | :--- |
| **`system`** | The Director | Defines guidelines, persona, tone, safety guardrails, output constraints (e.g. JSON), and domain rules. | Set once at the beginning of the message list. |
| **`user`** | The Human | Sends queries, commands, or prompts to be answered. | Sent every turn. |
| **`assistant`** | The LLM | The generated response matching user prompt + system guidelines. | Auto-generated by the model; stored in database and appended to subsequent requests. |

### The Power of the System Prompt
The system message acts as a **behavioral filter** and sets the model's **initial mindset**:
- **Mindset Shifting:** A user query (*"Explain derivatives"*) is answered completely differently if the system role is set to *Math Professor* (formal, rigorous) vs. a *Stand-up Comedian* (humorous, simple).
- **Strict Constraints:** Instructing the model to *"always respond in valid JSON"* or *"summarize in exactly three bullet points"* prevents generic responses and ensures programmatic integration.

---

## 3. Under the Hood: Text Generation & Message Lifecycles (Files 4, 5 & 7)

### Statelessness and the "Illusion of Memory"
> [!IMPORTANT]
> **LLMs have no state.** They do not save memory, learn from inference, or update weights during a chat session. The "memory" is an application-side database (Redis, Postgres, local storage) that compiles the message list and resends the *entire* history back to the model with every new request.

### The 6-Step Text Generation Process
LLMs are auto-regressive; they predict text **one token at a time** using this cycle:
```
[Input Text] ➔ [1. Tokenization] ➔ [2. Embeddings] ➔ [3. Attention] ➔ [4. Probability Prediction] ➔ [5. Token Selection (Decoding)] ➔ [6. Append & Repeat]
```

1. **Tokenization:** Splits text into numeric tokens (words, sub-words, characters, punctuation).
2. **Embeddings:** Converts token IDs into high-dimensional vectors representing semantic meaning. Related words lie close to each other in semantic space.
3. **Attention (Transformer Core):** Checks all tokens in the context window. Weights relationships to understand which past tokens (e.g., subject "cat") relate to the current token (e.g., verb "sat on").
4. **Probability Prediction:** Calculates a probability distribution over the model's entire vocabulary.
5. **Token Selection (Decoding):** Selects a token from the distribution using a decoding algorithm.
6. **Repeat:** Appends the chosen token to the input and feeds it back into Step 1 until a stop sequence (like `<|endoftext|>`) is generated.

### E2E Chat Completion Request Lifecycle
When a user inputs: *"What is my name?"* after saying *"My name is Ninja"*:
```
1. USER INPUT: User enters "What is my name?"
       │
       ▼
2. WRAP MESSAGE: Application creates: {"role": "user", "content": "What is my name?"}
       │
       ▼
3. RETRIEVE HISTORY: App pulls past messages from DB/Session:
   - System: "You are a helpful assistant."
   - User: "My name is Ninja."
   - Assistant: "Nice to meet you, Ninja!"
       │
       ▼
4. FLATTEN HISTORY: App stitches them into a single raw text string (flattening):
   "System: You are a helpful assistant. User: My name is Ninja. Assistant: Nice to meet you, Ninja! User: What is my name?"
       │
       ▼
5. TOKENIZE & EMBED: Text string converted into vectors.
       │
       ▼
6. LLM RUN (ATTENTION): Attention mechanism links "my name" in the query with "Ninja" in the history.
       │
       ▼
7. AUTO-REGRESSIVE LOOP: Model outputs "Your", " name", " is", " Ninja", "." token by token.
       │
       ▼
8. DECODE & SAVE: App converts tokens to text, wraps it as assistant message, writes to DB, and returns it to user.
```

---

## 4. Decoding Strategies (File 6)

Decoding strategies determine how the model picks the next token from the probability distribution.

| Strategy | Selection Rule | Creativity | Accuracy | Use Cases | Pros & Cons |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Greedy Decoding** | Always picks the token with the absolute **highest probability**. | Low (0) | Very High | Math, code, SQL queries, factual lookups. | **Pros:** Fast, stable, deterministic.<br>**Cons:** Repetitive, boring, can get stuck in loops. |
| **Random Sampling** | Randomly samples from the distribution. | Very High | Low | Creative writing, brainstorming, poetry. | **Pros:** Extremely diverse.<br>**Cons:** High hallucination risk, nonsensical outputs. |
| **Top-$K$ Sampling** | Limits choices to the top $K$ most probable tokens, then samples. | Medium | High | General chatbots. | **Pros:** Keeps responses creative while blocking rare/weird tokens.<br>**Cons:** Hard to choose static $K$; does not scale well to high-confidence situations. |
| **Top-$P$ Sampling** *(Nucleus)* | Samples from the smallest set of tokens whose cumulative probability exceeds $P$ (e.g. 0.90). | High | High | Modern AI assistants, customer support. | **Pros:** Dynamic. In confident situations, set is small; in uncertain situations, set is broad.<br>**Cons:** Complex, non-deterministic. |

### Temperature vs. Top-$P$
- **Temperature ($T$):** Compresses or flattens the probability distribution.
  - *Low Temperature ($T \to 0$):* Makes the distribution peaky (approaches greedy decoding).
  - *High Temperature ($T > 1$):* Flattens the distribution, giving low-probability tokens a higher chance (adds chaos/creativity).
- **Top-$P$:** Truncates the tail of the distribution dynamically. They are often combined: Top-$P$ narrows the pool of candidates first, and Temperature adjusts the probabilities within that pool.

---

## 5. Hands-on Session: Google GenAI SDK (File 9)

### Installation
```bash
pip install google-genai
```

### Python Implementation: Single Prompt vs. Chat Session
```python
from google import genai

# Initialize the Client
client = genai.Client(api_key="YOUR_API_KEY")

# 1. Single Prompt (Stateless - generate_content)
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="My name is Rajesh."
)
# Note: Next generate_content() call will NOT remember Rajesh.

# 2. Multi-turn Chat (Stateful SDK wrapper - client.chats)
chat = client.chats.create(model="gemini-2.5-flash")

# First Turn
response1 = chat.send_message("I have 2 dogs in my house.")
print(response1.text)

# Second Turn (Pronoun resolution: "they")
response2 = chat.send_message("What breed do you think they are?")
print(response2.text)

# Inspecting Conversation History
print("\nConversation History Log:")
for message in chat.get_history():
    role = message.role.capitalize()
    text = message.parts[0].text
    print(f"{role}: {text}")
```

---

## 6. Context Windows & Context Management (Files 4, 10 & 11)

### The Context Window & Token Limits
Every LLM has a hard limit on the total number of tokens it can process at once (e.g., 8k, 128k, or 1M). This count includes **System Instructions + Complete Chat History + New User Message + Generated Response**.
- **Whiteboard Analogy:** Like writing on a whiteboard with limited space—eventually, old messages must be erased to make room for new ones.
- **Context Window Full:** Older messages fall outside the window. The model fails to read them, leading to "forgetting" past details.

### Context Window Sizes of Popular Models

| Model | Maximum Context Window |
| :--- | ---: |
| **GPT-4o / GPT-4 Turbo** | 128,000 tokens |
| **Claude 3.5 Sonnet / Claude 2.1** | 200,000 tokens |
| **Gemini 1.5 Pro / 2.5 Pro** | 1,000,000 to 2,000,000 tokens |

### The Three Context Management Strategies
1. **Truncation (Sliding Window)**
   - *Concept:* Discards the oldest messages when context limit is reached.
   - *Pros:* Very simple, cheap, fast, zero latency overhead.
   - *Cons:* Complete loss of long-term history.
2. **Summarization (Memory Consolidation)**
   - *Concept:* Compresses older messages into a short summary and injects it after the system prompt.
   - *Pros:* Saves tokens while keeping long-term context.
   - *Cons:* Incurs additional API cost and latency for background summarization calls. Fine details (e.g. allergies) might get blurred.
3. **Prioritization (Selective Pruning)**
   - *Concept:* Keeps only high-value messages (e.g., system instructions, persistent facts) and filters out greetings, small talk, and thank-you notes.
   - *Rule-Based Prioritization:* Uses hardcoded regex/heuristics to strip out small talk.
   - *Embedding-Based Relevance Scoring:* Converts messages into vectors. Compares the vector of the *current user query* to *past message vectors* using cosine similarity. Only retrieves and appends the most semantically relevant messages.

---

## 7. Cost Management Strategies (File 12)

### Why Context Management is Cost Engineering
Commercial LLM APIs charge based on **Input Tokens** and **Output Tokens**.
$$\text{Cost} = (\text{Input Tokens} \times \text{Input Rate}) + (\text{Output Tokens} \times \text{Output Rate})$$

In a multi-turn chat, if context is not managed:
- **Turn 1:** 100 input tokens.
- **Turn 2:** 200 input tokens (resent turn 1 + reply + turn 2).
- **Turn 20:** 5000+ input tokens.

Without pruning, cost scales quadratically. Context management keeps input prompts small, lowering bills and latency.

### Example Cost Reductions
- **Without Optimization:** Sending a full 3500-token conversation history for a 500-token reply = **4000 billable tokens**.
- **With Optimization (Summarized + Pruned):** Ingesting a compressed 450-token context + 500-token reply = **950 billable tokens** (approx. **76% cost reduction**).

---

## 8. OpenAI-Compatible Gemini SDK (File 12)

If an application is written using the OpenAI Chat Completions SDK, developers can switch the backend provider to Google Gemini with minimal code changes.

```python
from openai import OpenAI

# Initialize OpenAI client pointing to the Gemini base URL
client = OpenAI(
    api_key="YOUR_GEMINI_API_KEY",  # Replace with Gemini Key
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"  # Set base URL
)

response = client.chat.completions.create(
    model="gemini-2.5-flash",  # Replace model with Gemini equivalent
    messages=[
        {
            "role": "system",
            "content": "You are a concise geography tutor."
        },
        {
            "role": "user",
            "content": "List three facts about Tokyo."
        }
    ]
)

print(response.choices[0].message.content)
```

### Migration Checklist

| Feature | Change Required? | Details |
| :--- | :---: | :--- |
| **API Key** | Yes | Switch from `OPENAI_API_KEY` to `GEMINI_API_KEY`. |
| **Base URL** | Yes | Update to `https://generativelanguage.googleapis.com/v1beta/openai/`. |
| **Model Name** | Yes | Swap `gpt-4o`/`gpt-3.5-turbo` to `gemini-2.5-flash` or `gemini-2.5-pro`. |
| **Messages Format** | No | Schema `[{"role": "...", "content": "..."}]` is fully compatible. |
| **Function Calling** | No | Fully supported (OpenAI `tools` syntax translates automatically). |

---

## 9. Comprehensive Revision Q&A Cheatsheet

### Q1: Why does ChatGPT appear to remember my name, even though LLMs are stateless?
**A:** It is an illusion of memory. LLMs do not retain state. The chat application stores the message history in a database. When you send a new query, the application retrieves the history, flattens it, and sends it along with the query to the LLM. The model reads the context again, allowing it to respond contextually.

### Q2: What is the purpose of the System Prompt, and how does it differ from a User prompt?
**A:** The `system` prompt sets the model's operational instructions, rules, persona, formatting constraints (e.g., JSON), and tone before the chat starts. It acts as a continuous background filter. The `user` prompt represents active inputs requesting answers. The model prioritizes system rules over user directions to maintain stability and prevent prompt injections.

### Q3: Explain the difference between Top-$K$ and Top-$P$ (Nucleus) sampling.
**A:**
- **Top-$K$** limits token selection to a fixed number ($K$) of highest-probability tokens. It does not adapt to the model's confidence.
- **Top-$P$** dynamically adjusts the selection pool by keeping the smallest set of tokens whose cumulative probability reaches a threshold ($P$). If the model is confident (e.g. 99% probability on one token), the pool is very small. If the model is uncertain, the pool expands.

### Q4: How does a Transformer model use the Attention mechanism in text generation?
**A:** Attention allows the model to map mathematical dependencies between all words in the input sequence. Instead of looking only at the last word, the model evaluates which past tokens are semantically important to the next token selection (e.g., matching plural subjects with correct verb tenses or resolving pronoun references over long distances).

### Q5: What is a Context Window, and what happens when it becomes full?
**A:** The context window is the maximum number of tokens (input + output) that a model can process in a single request. If it is full, subsequent API calls will fail. Developers must implement context management strategies like **Truncation** (deleting old messages), **Summarization** (condensing old messages), or **Prioritization** (keeping system instructions and core facts, dropping small talk) to fit within the limit.

### Q6: Why do we flatten JSON message objects before sending them to the LLM?
**A:** LLMs are text-to-text probability calculators that ingest a single continuous sequence of tokens. They do not process JSON arrays natively. Flattening converts structured objects containing roles (`system`, `user`, `assistant`) into formatted text prompts (e.g. using delimiters or tags) that the model's tokenizer can process sequentially.

### Q7: Describe how Embedding-Based Relevance Scoring is used in prioritization.
**A:** When a user sends a message, the system creates vector embeddings for the *current message* and all *past messages* in the database. It computes the similarity score (such as cosine similarity) between them. Messages with high similarity scores are prioritized and sent to the LLM, while semantically unrelated messages (e.g. small talk or other topics discussed hours ago) are pruned out, saving token cost and context space.

### Q8: What changes must you make to migrate an existing OpenAI-integrated application to Google Gemini?
**A:** To use Gemini with the OpenAI SDK, you must:
1. Initialize the client using a Google Gemini API Key.
2. Override the `base_url` to Google's compatibility URL: `https://generativelanguage.googleapis.com/v1beta/openai/`.
3. Update the `model` parameter to a Gemini model key (e.g., `gemini-2.5-flash`).
The messaging schema, function definitions, and request structures do not need to be rewritten.
