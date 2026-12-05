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
# Module 5: Workflow Pattern: Evaluator-Optimizer

In this module, we examine the **Evaluator-Optimizer Workflow Pattern**—a battle-tested strategy where a Producer model generates output draft candidates while a Grader model evaluates results and feeds targeted revisions back into an iterative improvement loop.

---

## 1. How the Evaluator-Optimizer Pattern Works

Rather than expecting an LLM to generate flawless output in a single pass, the Evaluator-Optimizer pattern splits execution into a **creation loop** and a **quality assurance loop**.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Producer as Producer LLM
    participant CodeExec as Renderer / Executor
    participant Grader as Grader LLM

    User->>Producer: Input Task (e.g. Image to 3D CAD)
    loop Iterative Refinement Loop
        Producer->>CodeExec: Generate Output / CadQuery Script
        CodeExec-->>Grader: Render Result Image / Payload
        Grader->>Grader: Evaluate against criteria & visual input
        alt Grader Approved
            Grader-->>User: Return Accepted Final Product
        else Grader Rejected
            Grader-->>Producer: Return Targeted Feedback & Error Log
        end
    end
```

---

## 2. Real-World Case Study: 2D Image to 3D CAD STEP Model

Consider a web application where users drag-and-drop a photo of a metal part, and the system produces an industry-standard 3D STEP CAD file.

1. **Description Step**: An LLM inspects the uploaded image and describes geometric features (diameters, chamfers, hole offsets).
2. **Producer Generation**: The Producer LLM uses the `CadQuery` Python library to generate code modeling the object.
3. **Execution & Rendering**: The system runs the CadQuery script to produce a 3D rendering.
4. **Grader Evaluation**: A Vision LLM Grader compares the rendered 3D image against the original photo.
5. **Feedback Loop**: If dimensions or holes mismatch, the Grader returns exact instructions to the Producer for correction until accepted.

---

## 3. Python Implementation: Evaluator-Optimizer Loop

```python
import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.2
)

def evaluator_optimizer_loop(task_description: str, max_rounds: int = 3) -> str:
    draft = ""
    feedback = ""
    
    for round_num in range(1, max_rounds + 1):
        print(f"\n--- Iteration Round {round_num} ---")
        
        # 1. Producer Step
        if round_num == 1:
            producer_prompt = f"Generate a high-quality solution for:\n{task_description}"
        else:
            producer_prompt = f"Task: {task_description}\nPrevious Draft:\n{draft}\n\nGrader Feedback to Fix:\n{feedback}\n\nGenerate revised draft."
            
        draft = llm.invoke(producer_prompt).content
        print(f"Producer Draft Snippet: {draft[:120]}...")
        
        # 2. Grader Step
        grader_prompt = f"""Evaluate this draft against the task requirements.
TASK: {task_description}
DRAFT: {draft}

Reply in JSON format:
{{"approved": true/false, "feedback": "detailed criticism if false"}}
"""
        evaluation = llm.invoke(grader_prompt).content
        print(f"Grader Evaluation: {evaluation[:120]}...")
        
        if '"approved": true' in evaluation.lower():
            print("\nDraft Approved by Grader!")
            return draft
            
        feedback = evaluation
        
    print("\nReached max rounds. Returning best candidate.")
    return draft
```
