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

# Part 4: How Chat Completion Actually Works

---

# Introduction

Before we understand how **Chat Completion** works, we first need to understand a fundamental concept:
> **How does a Large Language Model (LLM) actually generate text?**

This is important because Chat Completion is **not a separate AI model**. Instead, it is a conversational interface built on top of a Large Language Model (LLM).

Whether you're interacting with ChatGPT, Gemini, Claude, Llama, or Mistral, they all rely on the same fundamental mechanism:
> **Predicting the next token based on the previous context.**

Once you understand this mechanism, it becomes much easier to understand how chatbots maintain conversations.

---

# How Does an LLM Generate Responses?

Contrary to what many people believe, an LLM **does not generate an entire paragraph at once.** Instead, it works **one token at a time**. Think of it as an extremely intelligent autocomplete. Instead of predicting the next word in a sentence like your mobile keyboard, an LLM predicts thousands of tokens continuously until a complete response is generated.

---

# Core Principle

An LLM repeatedly performs one simple task:
> **Given everything I've seen so far, what is the most likely next token?**

Then it repeats this process again. And again. And again. Until the response is complete.

---

# Example

Suppose the user writes:
```
The sky is
```
The model predicts:
```
blue
```
Now the sentence becomes:
```
The sky is blue
```
Next prediction might be:
```
.
```
The sentence becomes:
```
The sky is blue.
```
Then another prediction:
```
It
```
Then:
```
looks
```
Then:
```
beautiful
```
Every response is built **one token at a time**.

---

# Step-by-Step: How an LLM Predicts the Next Token

The complete generation process can be divided into six steps:
```
Input Text → Tokenization → Embeddings → Attention → Probability Prediction → Token Selection → Repeat Until Complete
```

Let's understand each step.

---

# Step 1: Tokenization

Before the model understands text, it first breaks the sentence into smaller pieces called **tokens**. A token may represent:
- A word
- Part of a word
- A punctuation mark
- A number
- A special character

The exact tokenization depends on the tokenizer used by the model.

## Example
Sentence:
```
The sky is blue.
```
Possible tokens:
```
"The"
" sky"
" is"
" blue"
"."
```

Another example:
```
FastAPI is amazing.
```
Possible tokens:
```
"Fast"
"API"
" is"
" amazing"
"."
```
Notice that a single word can sometimes become multiple tokens.

## Why Tokenization?
Computers cannot directly understand text. Instead of processing sentences, the model processes numerical representations of tokens. Tokenization is the first step toward that conversion.

---

# Step 2: Convert Tokens into Numbers (Embeddings)

Language models do not understand text; they understand numbers. Every token is converted into a numerical vector called an **embedding**.

## What Is an Embedding?
An embedding is a list of numbers representing the meaning of a token.

Example (simplified):
```
Sky   ➔ [0.42, -0.13, 0.89, ...]
Cloud ➔ [0.41, -0.15, 0.91, ...]
```
Since "sky" and "cloud" are related, their vectors are close together in mathematical space.

## Real-World Analogy
Imagine every word has its own GPS coordinates:
```
Sky   ➔ (120, 450)
Cloud ➔ (118, 448)
Pizza ➔ (900, 100)
```
Words with similar meanings are located close to each other.

---

# Step 3: Understanding Context Using Attention

This is where the **Transformer architecture** performs its magic. Instead of looking only at the previous word, the model looks at **all previous tokens**. It determines:
- Which words are important
- Which words relate to each other
- Which words influence the next prediction

This mechanism is called **Attention**.

## Example
Sentence:
```
The cat sat on the ___
```
The model notices:
- "cat" is the subject.
- "sat on" usually refers to a location.

Therefore, likely predictions are:
- mat
- sofa
- floor

Unlikely predictions include:
- elephant
- rocket
- banana

The model assigns higher importance to contextually relevant words.

## Why Is Attention Important?
Without attention, the model would only look at the previous word. With attention, it considers the **entire sentence** before predicting the next token. This enables:
- Better grammar
- Better reasoning
- Long-range understanding
- Context-aware generation

---

# Step 4: Predict the Next Token

After understanding the context, the model calculates the probability of every possible next token.

Example:
Current sentence:
```
The cat sat on the
```

Possible predictions:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| chair | 0.03 |
| banana | 0.01 |
| elephant | 0.0001 |

Notice that every possible token receives a probability score. The model is saying: "I'm 65% confident the next token is 'mat'. There is a 20% chance it is 'sofa'. There is only a 0.01% chance it is 'banana'." The model has not generated anything yet; it has only calculated probabilities.

---

# Step 5: Select the Next Token

Once the probabilities are computed, the model must decide:
> **Which token should actually be generated?**

This decision is made using a **decoding strategy**. Different decoding strategies produce different types of responses. Some prioritize accuracy, others prioritize creativity, and others try to balance both.

The most common decoding strategies are:
- Greedy Decoding
- Random Sampling
- Top-$k$ Sampling
- Top-$p$ (Nucleus Sampling)

We'll study these in detail in the next part.

---

# Step 6: Repeat the Entire Process

Once a token has been selected, it is appended to the sentence. The updated sentence becomes the input for the next prediction.

Example:
Initial input:
```
The cat sat on the
```
Prediction:
```
mat
```
Updated sentence:
```
The cat sat on the mat
```
Now the model predicts the next token.
Possible prediction:
```
.
```
Updated sentence:
```
The cat sat on the mat.
```
Again:
Prediction:
```
It
```
Updated sentence:
```
The cat sat on the mat. It
```
This continues until the response is complete.

---

# Visualizing the Process

```text
Input ➔ Tokenize ➔ Convert to Embeddings ➔ Attention ➔ Calculate Probabilities ➔ Choose Next Token ➔ Append Token ➔ Repeat
```
Every response generated by ChatGPT follows this exact loop.

---

# Why Doesn't the Model Know the Entire Answer Immediately?

A common misconception is that the model "writes" the entire paragraph instantly. It doesn't. Instead, it predicts one token, then uses that token to predict the next, and continues until completion. It is very similar to how autocomplete works—just on a much larger and more intelligent scale.

## Example
Imagine typing in ChatGPT: "Write a poem about the moon."
The model might internally generate:
```
The ➔ moon ➔ shines ➔ brightly ➔ through ➔ the ➔ silent ➔ night ➔ ...
```
Each token is predicted only after the previous one has been selected.

---

# Why This Matters
Understanding token-by-token generation explains why:
- Models sometimes change direction midway through a response.
- Responses can vary even for the same prompt.
- Generation speed depends on output length.
- Decoding strategies influence creativity and accuracy.

Every response is the result of thousands of probability calculations happening in real time.

---

# Key Takeaways
- Chat Completion is built on top of standard text generation.
- LLMs do **not** generate complete paragraphs instantly.
- Every response is generated **one token at a time**.
- Before generation begins:
  - Text is tokenized.
  - Tokens are converted into embeddings.
  - Attention helps the model understand context.
- The model computes probabilities for all possible next tokens.
- A decoding strategy selects one token.
- The selected token becomes part of the input for the next prediction.
- This loop continues until the response is complete.

---

# What's Next?

In **Part 5**, we will explore **Decoding Strategies** in detail, including:
- Greedy Decoding
- Random Sampling
- Top-$k$ Sampling
- Top-$p$ (Nucleus Sampling)

We'll compare their advantages, disadvantages, and learn when each strategy should be used in real-world AI applications.
