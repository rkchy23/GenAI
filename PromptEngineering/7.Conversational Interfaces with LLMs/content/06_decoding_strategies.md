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

# Part 5: Decoding Strategies in Large Language Models

---

# Introduction

In Part 4, we learned that after understanding the context, an LLM predicts the probability of every possible next token.

For example:
Current sentence:
```text
The cat sat on the
```

The model predicts:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |
| elephant | 0.0001 |

At this stage, the model **knows the probability of every possible next token**, but it still has one important decision to make:
> **Which token should actually be generated?**

This decision is made using **Decoding Strategies**.

---

# What is a Decoding Strategy?

A **Decoding Strategy** is the algorithm used by a language model to choose the next token from all possible predicted tokens. Although the model knows the probabilities, it does not always choose the highest one. Different decoding strategies produce different behaviors. Some generate:
- Accurate responses
- Creative stories
- Diverse conversations
- Deterministic answers

---

# Why Are Decoding Strategies Important?

Consider the following probabilities:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| chair | 0.04 |
| banana | 0.01 |

Different decoding strategies will choose different tokens from this same probability distribution. That is why asking ChatGPT the same question multiple times can sometimes produce different responses.

---

# Common Decoding Strategies

The most widely used decoding methods are:
1. Greedy Decoding
2. Random Sampling
3. Top-$k$ Sampling
4. Top-$p$ (Nucleus Sampling)

Let's understand each one in detail.

---

# 5.1 Greedy Decoding

## Definition
Greedy Decoding always selects the token with the **highest probability**. It never considers any other option.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |

Greedy Decoding chooses `mat` because it has the highest probability.

---

## Visual Representation
```
Possible Tokens (mat 65%, sofa 20%, floor 10%, banana 1%) ➔ Choose Highest ➔ mat
```

---

## Characteristics
- Always deterministic
- Same input produces the same output
- Very fast
- No randomness

---

## Advantages
- Fast
- Predictable
- Stable output
- Excellent for factual tasks

Examples:
- Mathematics
- Code generation
- SQL queries
- Technical documentation

---

## Disadvantages
- Less creative
- Repetitive
- Can generate boring responses
- Doesn't explore alternative possibilities

---

## Real-World Example
Question:
```
What is 2 + 2?
```
Greedy Decoding:
```
4
```
There is only one correct answer. No creativity is needed.

---

# 5.2 Random Sampling

## Definition
Instead of always selecting the highest probability token, Random Sampling chooses a token randomly, but higher probability tokens have a greater chance of being selected.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |

Possible outputs: `mat` or `sofa` or `floor`. Although "mat" is the most likely, there is still a chance that another token may be selected.

---

## Visual Representation
```
Possible Tokens (mat 65%, sofa 20%, floor 10%, banana 1%) ➔ Random Choice ➔ mat / sofa / floor
```

---

## Characteristics
- Introduces randomness
- Responses vary
- More natural
- Less predictable

---

## Advantages
- Creative responses
- More diverse conversations
- Less repetition
- Better storytelling

---

## Disadvantages
- Can produce inconsistent answers
- Occasionally generates incorrect or nonsensical responses
- Not suitable for precision-critical applications

---

## Real-World Example
Prompt:
```
Write a fantasy story.
```
Random Sampling may produce a completely different story every time.

---

# 5.3 Top-$k$ Sampling

## Definition
Top-$k$ Sampling limits the selection to only the **top $k$ highest probability tokens**. The final token is randomly selected from this smaller group.

---

## Example
Suppose $k = 3$.

Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| chair | 0.04 |
| banana | 0.01 |

The model ignores `chair` and `banana` and only keeps:
```
mat
sofa
floor
```
Then it randomly selects one of these three.

---

## Visual Representation
```
Original Tokens ➔ Top 3 (mat, sofa, floor) ➔ Random Selection
```

---

## Advantages
- Balances creativity and accuracy
- Eliminates extremely unlikely tokens
- Generates more meaningful responses

---

## Disadvantages
- Choosing the value of $k$ is difficult
- Rare but relevant tokens may be ignored
- Fixed size doesn't adapt to different situations

---

## Real-World Example
Prompt:
```
Suggest a restaurant.
```
Instead of considering every restaurant, the model first selects the three best options, then randomly chooses one.

---

# 5.4 Top-$p$ Sampling (Nucleus Sampling)

## Definition
Instead of selecting a fixed number of tokens, Top-$p$ Sampling selects the **smallest set of tokens whose cumulative probability exceeds a threshold $p$**.

For example, $p = 0.90$. The model keeps adding tokens until the cumulative probability reaches 90%.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.08 |
| chair | 0.04 |
| banana | 0.02 |
| elephant | 0.01 |

Cumulative probabilities:
| Token | Cumulative |
|---|---:|
| mat | 0.65 |
| sofa | 0.85 |
| floor | 0.93 |

If $p = 0.90$, the selected pool becomes:
```
mat
sofa
floor
```
Only these tokens participate in the random selection.

---

## Visual Representation
```
Probability Distribution ➔ Keep Until 90% (mat, sofa, floor) ➔ Random Selection
```

---

## Why Is It Better Than Top-$k$?
Top-$k$ always keeps a fixed number of tokens. Example: Top-5 always keeps five tokens, even when the model is already very confident.

Top-$p$ adapts dynamically. If the model is very confident, it keeps fewer tokens. If the model is uncertain, it keeps more tokens.

---

## Advantages
- Dynamic selection
- More natural responses
- Better balance between creativity and accuracy
- Preferred by modern LLMs

---

## Disadvantages
- Slightly more complex
- Output changes between runs
- Requires tuning of $p$

---

# Comparison of Decoding Strategies

| Strategy | Creativity | Accuracy | Deterministic | Use Cases |
|---|---|---|---|---|
| Greedy | Low | Very High | Yes | Math, Code, SQL |
| Random Sampling | Very High | Low | No | Stories, Brainstorming |
| Top-$k$ | Medium | High | No | General Chatbots |
| Top-$p$ | High | High | No | Modern AI Assistants |

---

# Which Strategy Do Modern LLMs Use?

Large Language Models such as ChatGPT, Gemini, Claude, and Llama generally use combinations of Temperature, Top-$p$ Sampling, and sometimes Top-$k$ Sampling.

Pure Greedy Decoding is rarely used for conversational AI because it often produces repetitive responses.

---

# Real-World Examples

## Mathematics
Question:
```text
What is 125 × 24?
```
Best strategy: Greedy Decoding
Reason: Only one correct answer exists.

---

## Story Generation
Prompt:
```text
Write a horror story.
```
Best strategy: Random Sampling
Reason: Creativity is more important than precision.

---

## Customer Support
Prompt:
```text
My payment failed.
```
Best strategy: Top-$p$ Sampling
Reason: Responses should be accurate while still sounding natural.

---

## Coding Assistant
Prompt:
```text
Write a FastAPI CRUD API.
```
Best strategy: Greedy or Low-Temperature Top-$p$
Reason: Code should be deterministic and correct.

---

# Interview Questions

### 1. What is a decoding strategy?
A decoding strategy determines how an LLM selects the next token after computing probabilities.

### 2. What is Greedy Decoding?
It always selects the token with the highest probability.

### 3. What is Random Sampling?
It randomly selects the next token based on probability distribution. Higher probability tokens are more likely to be chosen.

### 4. What is Top-$k$ Sampling?
It limits token selection to the top $k$ highest-probability tokens before randomly choosing one.

### 5. What is Top-$p$ Sampling?
It selects the smallest set of tokens whose cumulative probability exceeds $p$, then randomly samples from that set.

### 6. Which decoding strategy is commonly used by ChatGPT?
Modern LLMs typically use **Top-$p$ Sampling** (often combined with **Temperature**) because it balances creativity and coherence.

---

# Key Takeaways
- After predicting token probabilities, an LLM must choose one token to generate.
- This selection process is controlled by a **Decoding Strategy**.
- **Greedy Decoding** always selects the highest-probability token.
- **Random Sampling** introduces randomness for creative outputs.
- **Top-$k$ Sampling** restricts selection to the top $k$ tokens.
- **Top-$p$ (Nucleus Sampling)** dynamically selects tokens based on cumulative probability.
- Modern conversational AI systems primarily rely on **Top-$p$ Sampling** because it produces more natural, varied, and human-like responses.

---

# What's Next?

In **Part 6**, we'll explore what happens behind the scenes when you send a message to ChatGPT or Gemini. We'll learn:
- How messages are wrapped into structured objects
- How conversation history is flattened into a prompt
- Tokenization and token generation
- Why ChatGPT appears to remember previous messages
- Why LLMs do **not** actually have memory
