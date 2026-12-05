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
# Module 6: Workflow Pattern: Parallelization

In this module, we examine the **Parallelization Workflow Pattern**—a strategy that breaks down complex multi-criteria requests into specialized parallel sub-tasks and aggregates their outputs into a final decision step.

---

## 1. The Single Prompt Cognitive Load Problem

When developers attempt to solve complex multi-attribute evaluations using a single massive prompt, the LLM experiences cognitive overload. Competing constraints (e.g., evaluating metal vs. polymer vs. ceramic suitability simultaneously) lead to missed details and hallucinations.

```mermaid
graph TD
    subgraph Heavy Single Request [Single Heavy Prompt - Cognitive Overload]
        Input1[Part Image & Specs] --> OnePrompt["Single Massive Prompt<br>(Evaluate Metal, Polymer, Ceramic, Composite & Wood at once)"]
        OnePrompt --> Output1[Unreliable Confused Result]
        style Heavy Single Request fill:#fee,stroke:#f88,stroke-width:1px
    end

    subgraph Parallelization Architecture [Parallelization Pattern - Focused Evaluation]
        Input2[Part Image & Specs] --> MetalReq["Worker 1: Metal Criteria Evaluation"]
        Input2 --> PolyReq["Worker 2: Polymer Criteria Evaluation"]
        Input2 --> CeramReq["Worker 3: Ceramic Criteria Evaluation"]

        MetalReq & PolyReq & CeramReq --> Aggregator["Aggregator Step<br>(Synthesize & Select Optimal Material)"]
        Aggregator --> Output2[High-Precision Recommendation]
        style Parallelization Architecture fill:#efe,stroke:#8f8,stroke-width:1px
    end
```

---

## 2. Real-World Case Study: Material Designer Application

Imagine building a material recommendation engine for mechanical engineers:

1. **Split Sub-tasks**: The system sends the part specification to multiple specialized evaluators concurrently.
2. **Parallel Execution**:
   * Worker 1 evaluates thermal tolerance against **Metal** standards.
   * Worker 2 evaluates weight and flexibility against **Polymer** standards.
   * Worker 3 evaluates wear resistance against **Ceramic** standards.
3. **Aggregation Step**: A final synthesizer prompt receives all three independent evaluations, compares trade-offs, and outputs the ultimate recommendation.

---

## 3. Key Benefits of Parallelization

* **Focused Attention**: Each LLM worker evaluates a single domain deeply without distraction.
* **Isolated Prompt Optimization**: Prompts for ceramic evaluation can be tuned independently without breaking metal prompts.
* **Seamless Scalability**: Adding a new material (e.g., Composites) requires adding one parallel function call rather than rewriting existing prompts.

---

## 4. Python Implementation: Async Parallelization Workflow

```python
import asyncio
import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.0
)

async def evaluate_material_aspect(part_description: str, material_type: str, criteria: str) -> str:
    prompt = f"Part: {part_description}\nEvaluate suitability for '{material_type}' based strictly on:\n{criteria}"
    res = await llm.ainvoke(prompt)
    return f"=== {material_type.upper()} EVALUATION ===\n{res.content}"

async def parallel_material_workflow(part_description: str):
    # 1. Define Parallel Worker Tasks
    tasks = [
        evaluate_material_aspect(part_description, "Metal", "High heat tolerance > 500C, high tensile strength."),
        evaluate_material_aspect(part_description, "Polymer", "Lightweight, corrosion resistance, low cost."),
        evaluate_material_aspect(part_description, "Ceramic", "Extreme wear resistance, electrical insulation."),
    ]
    
    # 2. Run Parallel Sub-tasks Simultaneously
    print("Executing parallel material evaluations...")
    evaluations = await asyncio.gather(*tasks)
    
    combined_evals = "\n\n".join(evaluations)
    
    # 3. Aggregate Results into Final Decision
    aggregator_prompt = f"""Compare the following 3 parallel evaluations for part: '{part_description}'.
Recommend the single best material with justification.

EVALUATIONS:
{combined_evals}
"""
    final_recommendation = await llm.ainvoke(aggregator_prompt)
    return final_recommendation.content

# Run parallel workflow
# asyncio.run(parallel_material_workflow("High-speed turbine gear exposed to hot corrosive gas."))
```
