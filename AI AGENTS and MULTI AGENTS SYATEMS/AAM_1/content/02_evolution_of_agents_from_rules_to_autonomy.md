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
</style>
# Module 2: Evolution of Agents: From Rules to Autonomy

In this module, we trace the 6-stage historical evolution of agents—from early hard-coded `if-then` rule systems to modern autonomous **Agentic AI**.

---

## 1. The 6-Stage Agent Evolutionary Timeline

```mermaid
timeline
    title 6-Stage Historical Evolution of AI Agents
    1950s - 1970s : Stage 1. Rule-Based Era
                  : If-Then statements, ELIZA, Thermostats
    1980s - 1990s : Stage 2. Reactive Agents
                  : Event-driven sensing, Robot vacuums, Obstacle avoidance
    1990s - 2000s : Stage 3. Deliberative Agents
                  : Internal world models, A* path planning, Chess AI
    2000s - 2010s : Stage 4. Learning Agents & RL
                  : Critic, Learning Element, Reinforcement Learning
    2010 - 2015   : Stage 5. Domain-Specific Intelligent Agents
                  : Siri, Netflix recommenders, AlphaGo
    2015 - Present: Stage 6. Modern Agentic AI
                  : LLM reasoning, Long-term memory, Tool use, Autonomy
```

---

## 2. Deep Dive Across Evolutionary Stages

### Stage 1: Rule-Based Era (1950s–1970s) – *The Obedient Robot*
* **Mechanism**: Operates on static `if-then` conditional rules.
* **Examples**: ELIZA therapist chatbot (1966), basic bi-metal thermostats.
* **Limitations**: Zero adaptability, cannot learn, fails on unexpected inputs.

### Stage 2: Reactive Agents (1980s–1990s) – *The Alert Machine*
* **Mechanism**: Continuously senses the environment and reacts immediately without internal state or long-term planning (event-driven programming).
* **Examples**: Early robot vacuums avoiding walls, obstacle-seeking lab robots.
* **Limitations**: No multi-step planning or strategic memory.

### Stage 3: Deliberative Agents (1990s–2000s) – *The Strategic Player*
* **Mechanism**: Maintains an internal world model, simulates future consequences, and executes search algorithms (A*, BFS/DFS) to plan action sequences.
* **Examples**: Chess-playing AI (Deep Blue), warehouse navigation robots.

```mermaid
graph TD
    Map[Internal World Model] --> Goal[Define Objectives]
    Goal --> Search["Search-Based Planning<br>(Simulate A* Paths)"]
    Search --> Decide[Reason & Select Route]
    Decide --> Exec[Execute Step-by-Step]
```

### Stage 4: Learning Agents (2000s–2010s) – *The Eager Student*
* **Mechanism**: Uses Reinforcement Learning (RL) with 4 core sub-components:
  1. **Learning Element**: Updates knowledge policies.
  2. **Performance Element**: Executes trial actions.
  3. **Critic**: Evaluates reward signals (+10 points for success, -5 for errors).
  4. **Problem Generator**: Drives exploration vs. exploitation.

### Stage 5: Domain-Specific Intelligent Agents (2010–2015)
* **Mechanism**: Machine learning models fine-tuned for narrow tasks (Siri, Netflix recommendations, AlphaGo).
* **Core Limitations**:
  1. **Fixed Script Adaptability**: Fails on complex unexpected compound scenarios.
  2. **Narrow Scope**: A flight bot cannot recommend nearby hotels.
  3. **Manual Coding Burden**: Requires manual updates for every rule change.

### Stage 6: Modern Agentic AI (2015–Present) – *The Supercharged Assistant*
* **Mechanism**: Fuses LLM reasoning, multimodal perception, tool execution, working memory, and cross-domain autonomy.

---

## 3. Evolutionary Master Comparison Matrix

| Stage | Agent Paradigm | Internal World Model? | Can Plan Ahead? | Learns from Experience? | Natural Language & Tools? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Rule-Based** | No | No | No | No (Pattern matching) |
| **2** | **Reactive** | No | No | No | No (Event listeners) |
| **3** | **Deliberative** | Yes | Yes (Search algorithms) | No | Limited |
| **4** | **Learning (RL)** | Partial | Yes (Probabilistic) | Yes (Reward signals) | No |
| **5** | **Domain-Specific** | Yes | Yes (Narrow domain) | Yes (Domain bound) | Basic voice commands |
| **6** | **Agentic AI** | Yes (Dynamic context) | Yes (LLM reasoning) | Yes (Feedback loops) | **Full NLP & Tool Execution** |
