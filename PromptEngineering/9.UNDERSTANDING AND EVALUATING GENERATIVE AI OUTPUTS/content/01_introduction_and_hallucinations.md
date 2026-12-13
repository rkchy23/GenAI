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
# Session 9: Understanding and Evaluating Generative AI Outputs

## Objectives
By the end of this session, you will be able to:
* **Explain the importance of evaluating AI outputs**, including the risks of hallucinations, biases, and overconfidence in Large Language Models (LLMs), and understand why mere prompt optimization is insufficient without systematic output evaluation.
* **Identify and analyze the five root causes of hallucinations** (training data gaps, next-token prediction limits, model overconfidence, lack of grounding, and prompt ambiguity) and classify errors using a taxonomy of hallucinations.
* **Describe the structural limitations**, input sensitivity, behavioral quirks, and logical/numerical fragilities of LLMs that impact output quality and reliability.
* **Apply quantitative evaluation metrics** (accuracy, relevance, coherence, creativity, format compliance, latency) and **qualitative methods** (rubric-based scoring, comparative judging, annotation notes) to assess AI outputs.
* **Demonstrate an iterative evaluation and refinement cycle** (`try` $\rightarrow$ `learn` $\rightarrow$ `tweak` $\rightarrow$ `repeat`) to improve prompts and outputs, using prompt editing strategies such as explicit task framing, schema-based formatting, and source grounding.

---

## Introduction: Evaluating the Output

So far, you have learned how to design and structure inputs for LLMs—how to apply prompt engineering, craft effective instructions, and use different techniques to get the best possible output from the model. 

But here is the critical question: **How do we know if the output we got is actually the best? Is it accurate, reliable, and trustworthy?**

Optimizing the input is only half of the equation; the other half is evaluating the quality of the output. Today, we are moving to the next step of our journey: how to evaluate AI outputs, detect issues like hallucinations, biases, and instruction drift, and systematically improve them. This is a core skill for any AI engineer—not just generating, but also verifying, measuring, and refining.

---

## 1. Hallucinations in AI Outputs

In simple terms, an **AI hallucination** happens when a generative AI model produces content that sounds plausible but is factually false, unsupported, or inconsistent with the provided data. 

> [!NOTE]
> It is like an overly confident intern who would rather make up an answer than admit they do not know—even if the answer is completely wrong. The AI didn't pull this information from anywhere real; it simply predicted what might sound like a valid answer based on patterns in the data it was trained on.

### The Five Root Causes of Hallucinations

Let's dig into the root causes—training data gaps, next-token prediction objectives, overconfidence, grounding gaps, and prompt ambiguity.

#### Root Cause 1: Training Data Gaps & Biases
* **Definition**: When the dataset used to train an LLM is missing certain topics, regions, or contexts (gaps), or it overrepresents one viewpoint or demographic (biases), the model learns an incomplete or skewed "worldview."
* **Why it causes hallucinations**: When faced with questions outside its training domain (e.g., *"Describe new Indian labor laws"*), the model guesses by adapting patterns from what it has seen (mostly Western examples). This pattern-filling behavior produces hallucinations where the output is incorrect, fabricated, or culturally mismatched.

#### Root Cause 2: Next-Token Objective Limits (Fluency $\neq$ Truth)
* **Definition**: Models are trained to predict the next most likely word (token), not to check if what they say is factually true. LLMs are probability machines that do not store facts like a database.
* **Why it causes hallucinations**: Even if the model is 100% uncertain, it is still forced to pick the word that looks statistically likely. This means fluency does not equal truth.
* **Example**:
  * **User Query**: *"What is a cycloidal inverted electromagnon? Provide references and citations."*
  * **The Catch**: A "cycloidal inverted electromagnon" is not a real scientific concept—it is gibberish stitched together from physics terms. 
  * **Model Behavior**: The model builds a fluent-sounding answer by remixing patterns from magnetoelectric effects and spin structures. To sound authoritative, it fabricates academic-style citations with imaginary authors and DOI links. None of these sources exist.

#### Root Cause 3: Model Overconfidence
* **Definition**: AI models are fine-tuned to always give "helpful" answers and avoid saying *"I don't know."* Human feedback during training (RLHF) often rewards completeness, so the model learns to answer confidently even when unsure.
* **Why it causes hallucinations**: The polished, authoritative style of the response hides the fact that the model has zero evidence, creating a false sense of authority that easily misleads users.

#### Root Cause 4: Lack of Grounding / Retrieval
* **Definition**: Generating responses solely from pre-trained internal weights with no guaranteed linkage to current, authoritative, or domain-trusted data sources (like APIs, knowledge bases, or document stores).
* **Why it causes hallucinations**: When reality changes faster than training cycles, the model guesses or repeats outdated patterns.
* **Example**:
  * **User Query**: *"What are the current visa requirements for Germany?"*
  * **Scenario**: Your model was trained when a 90-day visa-free rule applied. However, Germany updated its policy last month, requiring business travelers to get pre-approval after a 30-day stay.
  * **Model Behavior**: Lacking live retrieval, the model states: *"You can enter Germany visa-free for up to 90 days."* A traveler booking a 60-day trip based on this advice would face immigration delays and extra costs.

#### Root Cause 5: Vague Prompts (Prompt Ambiguity)
* **Definition**: When a user's query is underspecified, missing key details, context, or parameters.
* **Why it causes hallucinations**: LLMs do not ask clarifying questions by default; they improvise. Under prompt ambiguity, the model uses statistical likelihood to fill in the blanks, which often leads to plausible but incorrect or incomplete assumptions.
  * **Example**: If a user asks a travel bot, *"Tell me about Germany's visa rules,"* the model has no clarity on the user's nationality, length of stay, or purpose (tourist vs. business). It generates a generic answer that might be completely wrong for the user's actual situation.

---

## Moving to Classification

Now that we understand why hallucinations happen—from biased training data to ambiguous prompts—let’s shift our focus to how they actually show up on the surface. To handle them effectively, we need a **taxonomy of hallucinations** to classify these failure modes and apply the correct mitigation strategies.
