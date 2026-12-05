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

tr:nth-child(even){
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
    text-decoration:none;*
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
    stroke: #30363d !important;
    fill: #161b22 !important;
}
.mermaid text.actor {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
}
.mermaid #arrowhead {
    fill: #8b949e !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #30363d !important;
}
.mermaid .noteText {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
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
# Session 1: Foundations of Generative AI
## Module 3: Deep Learning & Artificial Neural Networks

### Objective
By the end of this module, you will be able to:
- Explain what **Artificial Neural Networks** are and how they mimic biological structures.
- Map the step-by-step workflow of **Deep Learning** (Input ➔ Hidden Layers ➔ Loss ➔ Backpropagation ➔ Weight Update).
- Illustrate the nested hierarchy of **AI vs. ML vs. DL**.

---

### What is Deep Learning?

**Deep Learning (DL)** is a specialized subfield of Machine Learning that utilizes multi-layered neural networks to learn representations from unstructured, raw data (such as images, audio waveforms, or large blocks of text) without manual feature engineering.

---

### Understanding Artificial Neural Networks

An **Artificial Neural Network (ANN)** consists of layers of interconnected nodes (artificial neurons). Each connection has an associated weight that determines the strength of the signal passing through it.

```text
[Input Layer] ➔─── [Hidden Layer 1] ➔─── [Hidden Layer 2] ➔─── [Output Layer]
 (Raw Pixels)       (Detects Edges)       (Detects Shapes)       (Class: "Cat")
```

1.  **Input Layer:** Receives the raw features of the data point (e.g., pixel intensities of an image or word tokens in a paragraph).
2.  **Hidden Layers:** Intermediate layers that perform mathematical transformations on the inputs. As data passes through these layers, the network extracts increasingly complex features.
    *   *Example in computer vision:* Layer 1 detects basic edges ➔ Layer 2 combines edges to detect shapes ➔ Layer 3 combines shapes to detect objects (e.g., eyes, ears).
    *   *The "Deep" in Deep Learning:* Refers to the presence of multiple hidden layers stacked sequentially.
3.  **Output Layer:** Generates the final prediction (e.g., classifying an image as a *"Cat"* or *"Dog"*, or predicting a house price).

---

### Deep Learning Execution Loop (How a Neural Network Learns)

To understand how a machine "learns," we can use the **Student Practice Test Analogy**:

Imagine a student preparing for a biology exam. To study, they follow a continuous loop:
1.  **Take the Test (Feedforward):** They answer the questions based on their current, incomplete knowledge.
2.  **Grade the Test (Loss Calculation):** They compare their answers to the answer key to see how many mistakes they made.
3.  **Analyze Mistakes (Backpropagation):** They review the wrong answers, tracing back to see which textbooks or rules led to their incorrect assumptions.
4.  **Update Knowledge (Weight Update):** They correct their mental models so they won't repeat those specific mistakes on the next practice test.

In a neural network, this cycle is called the **Deep Learning Execution Loop** and consists of four main phases (Feedforward, Loss Calculation, Backpropagation, and Weight Update).

```mermaid
graph TD
    %% Styling Nodes
    style X1 fill:#161b22,stroke:#58a6ff,stroke-width:2px,color:#fff
    style X2 fill:#161b22,stroke:#58a6ff,stroke-width:2px,color:#fff
    style W1 fill:#0d1117,stroke:#bc8cff,stroke-width:2px,color:#bc8cff
    style W2 fill:#0d1117,stroke:#bc8cff,stroke-width:2px,color:#bc8cff
    style Sum fill:#161b22,stroke:#d29922,stroke-width:2px,color:#fff
    style Act fill:#161b22,stroke:#3fb950,stroke-width:2px,color:#fff
    style Out fill:#161b22,stroke:#58a6ff,stroke-width:2px,color:#fff
    style Target fill:#0d1117,stroke:#8b949e,stroke-width:2px,color:#e6edf3
    style Loss fill:#2d1a1a,stroke:#f85149,stroke-width:2px,color:#f85149
    style Optimizer fill:#120d1e,stroke:#bc8cff,stroke-width:2.5px,color:#bc8cff

    subgraph Inputs ["1. Input Layer"]
        X1["Input 1 (x₁)"]
        X2["Input 2 (x₂)"]
    end

    subgraph Weights ["2. Forward Weights"]
        W1["Weight 1 (w₁) <br> (Forward Slider)"]
        W2["Weight 2 (w₂) <br> (Forward Slider)"]
    end

    subgraph Neuron ["3. The Neuron Processing"]
        Sum["Summing Junction (∑)<br>z = (x₁·w₁) + (x₂·w₂) + Bias"]
        Act["Activation Function (f)<br>Output = f(z)"]
    end

    Out["Prediction (y_pred)"]
    Target["Actual Truth (y_true)"]

    subgraph Feedback ["4. The Reverse Balancing Loop"]
        Loss["Loss Function<br>Calculates Error (E)"]
        Optimizer["Backpropagation & Gradient Descent<br>(Reverse Weight Balancer)"]
    end

    X1 -->|Pass value| W1
    X2 -->|Pass value| W2
    W1 -->|Multiply| Sum
    W2 -->|Multiply| Sum
    Sum --> Act
    Act --> Out

    Out -->|Compare| Loss
    Target -->|Compare| Loss

    Loss -- "Propagate Error Backwards" --> Optimizer
    Optimizer -- "Adjust Weight: w₁ = w₁ - (Learning Rate × Gradient)" --> W1
    Optimizer -- "Adjust Weight: w₂ = w₂ - (Learning Rate × Gradient)" --> W2

    linkStyle 6,7 stroke:#f85149,stroke-width:2px;
    linkStyle 8,9,10 stroke:#bc8cff,stroke-width:3px,stroke-dasharray: 5 5;
```

#### Forward Weights vs. Reverse Balancing Weights

To understand this balancing mechanism:
* **Forward Weights ($w$):** Think of these as **importance sliders** (numbers usually between -1 and 1) that determine how much weight/attention a neuron gives to an input feature. The inputs are multiplied by their forward weights to generate a prediction.
* **Reverse Balancing Weights:** Once the **Loss Function** computes the prediction error ($E$), the network works backward. It calculates gradients to determine how the error changes with respect to each weight. The optimizer then adjusts the weights in the **opposite (reverse) direction** to reduce the error (a process called *Gradient Descent*):
  $$\text{New Weight} = \text{Old Weight} - (\text{Learning Rate} \times \text{Gradient})$$
  This functions as a negative feedback loop to "balance" the network settings.

---

#### 1. Feedforward (The Forward Pass / Prediction)
The input data (e.g., features of a house, like size and location) is entered into the network. 
*   **The Math:** Inside each neuron, the inputs are multiplied by numerical knobs called **Weights** and adjusted by a **Bias**:
    $$\text{Output} = (\text{Input}_1 \times \text{Weight}_1) + (\text{Input}_2 \times \text{Weight}_2) + \text{Bias}$$
*   **The Path:** This value is passed through an Activation Function and sent to the next layer. This continues forward until the output layer generates a prediction (e.g., predicting a house price of \$350,000).

#### 2. Loss Calculation (The Error Metric / Evaluation)
We compare the model's guess against the actual correct answer (e.g., the actual sales price of the house was \$400,000).
*   The **Loss Function** calculates the difference between the prediction and the target, returning an error score (e.g., Mean Squared Error).
*   **High Loss:** A poor prediction (the network is guessing blindly).
*   **Low Loss:** An accurate prediction (the network's settings are well-tuned).

#### 3. Backpropagation (Tracing the Culprits / Feedback)
Once the error score is calculated, the network sends this feedback **backward** through the layers—from the output layer back to the input layer.
*   **The Goal:** The network needs to know: *"Which specific weights (knobs) were responsible for the \$50,000 error, and by how much?"*
*   **The Math:** Using calculus (specifically the **Chain Rule**), the network calculates the **Gradient** of the loss for each weight. The gradient represents the slope of the error—it tells us how much the error will increase or decrease if we turn a specific weight knob.

#### 4. Weight Update & Gradient Descent (Turning the Knobs / Optimization)
An optimization algorithm, most commonly **Gradient Descent**, adjusts the weights to minimize the error.
*   **What are Weights?** Weights are the internal "volume sliders" (typically values between -1 and 1) that dictate how much attention a neuron pays to a specific input feature.
*   **What is Gradient Descent?** Imagine you are lost in a thick fog on a mountain (representing high error) and want to find the valley floor (representing the lowest error). Since you cannot see the valley, you feel the slope of the ground under your feet (the gradient) and take a step in the steepest downward direction. 
*   **The Formula:** The weights are adjusted slightly in the opposite direction of the gradient:
    $$\text{New Weight} = \text{Old Weight} - (\text{Learning Rate} \times \text{Gradient})$$
*   **Learning Rate (Step Size):** Determines how large of a step we take downhill.
    *   *If the learning rate is too high:* We take giant leaps and might jump right over the valley of lowest error (unstable training).
    *   *If the learning rate is too low:* We take tiny baby steps, taking a long time to reach the bottom (slow, expensive training).

---

#### The Iterative Result
This execution loop is repeated millions of times over the training dataset across multiple **epochs** (full passes of the dataset). Over time, the weights converge to their optimal values, resulting in a **Trained Model** that can generalize and generate accurate predictions on new, unseen data.

---

### The Nested Hierarchy: AI vs. ML vs. DL

To clarify how these fields interrelate, think of them as concentric circles:

```text
┌────────────────────────────────────────────────────────┐
│ Artificial Intelligence (AI)                           │
│ (Broad field of creating smart machines/programs)     │
│   ┌──────────────────────────────────────────────────┐ │
│   │ Machine Learning (ML)                            │ │
│   │ (Algorithms that learn patterns from data)       │ │
│   │   ┌────────────────────────────────────────────┐ │ │
│   │   │ Deep Learning (DL)                         │ │ │
│   │   │ (Neural networks with hidden layers)       │ │ │
│   │   └────────────────────────────────────────────┘ │ │
│   └──────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────┘
```

*   **Artificial Intelligence (AI):** The overarching goal of creating systems that simulate human intelligence, including rule-based programs.
*   **Machine Learning (ML):** A subset of AI focused on algorithms that learn statistical patterns from data to improve accuracy without being explicitly programmed.
*   **Deep Learning (DL):** A subset of ML that uses deep neural networks to automatically learn features from unstructured data.
