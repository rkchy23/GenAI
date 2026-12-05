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
# Module 7: Workflow Pattern: Chaining

In this module, we examine the **Chaining Workflow Pattern**—a sequential pipeline where complex tasks are divided into linear sub-tasks, with each step building directly on the output of the previous stage.

---

## 1. How Chaining Workflows Function

Instead of expecting an LLM to research, outline, write, format, and apply 10 strict negative constraints in a single pass, **Chaining** breaks execution into sequential sub-tasks.

```mermaid
graph LR
    Step1["Step 1: Topic Selection<br>(Extract Trending Subject)"] --> Step2["Step 2: Fact Research<br>(Gather Key Points)"]
    Step2 --> Step3["Step 3: Initial Draft<br>(Write Raw Script)"]
    Step3 --> Step4["Step 4: Constraint Revision<br>(Remove Emojis & AI Phrasing)"]
    Step4 --> Step5["Step 5: Media Generation<br>(TTS & Avatar Video)"]
```

---

## 2. Solving "The Long Prompt Constraint Problem"

When developers include numerous negative constraints in a single prompt (*"Do NOT mention you are an AI"*, *"Do NOT use emojis"*, *"Do NOT use cringey corporate jargon"*), the LLM experiences instruction dilution and violates constraints.

### The Two-Step Chaining Solution
* **Step 1 (Creation Pass)**: Generate the content draft freely, focusing on depth and structure.
* **Step 2 (Revision Pass)**: Feed the generated draft back to the LLM with a prompt dedicated strictly to constraint enforcement:

```python
# Step 2 Revision Prompt
revision_prompt = """Revise the text below to strictly enforce these rules:
1. Remove any sentence identifying the author as an AI.
2. Strip out all emojis.
3. Replace casual or cringey slang with professional technical phrasing.

TEXT:
{draft_text}
"""
```

---

## 3. Real-World Case Study: Social Media Video Automation

```mermaid
sequenceDiagram
    autonumber
    actor System
    participant LLM1 as LLM Researcher
    participant LLM2 as LLM Scriptwriter
    participant LLM3 as LLM Constraint Corrector
    participant API as TTS & Social API

    System->>LLM1: Research trending technical topic
    LLM1-->>System: Detailed Fact Sheet
    System->>LLM2: Write 60-second video script from Fact Sheet
    LLM2-->>System: Initial Video Script (Contains Emojis)
    System->>LLM3: Strip Emojis & enforce professional script rules
    LLM3-->>System: Clean Polished Script
    System->>API: Generate Avatar Video & Post to Social Platform
```

---

## 4. Python Implementation: Sequential Chaining Pipeline

```python
import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.2
)

def chaining_script_workflow(topic: str) -> str:
    # 1. Step 1: Research & Outline
    prompt1 = f"Research and outline 3 key technical facts about: {topic}"
    outline = llm.invoke(prompt1).content
    print("=== Step 1 Outline Complete ===")
    
    # 2. Step 2: Draft Video Script
    prompt2 = f"Using this outline, write a 60-second video script:\n{outline}"
    draft_script = llm.invoke(prompt2).content
    print("=== Step 2 Draft Complete ===")
    
    # 3. Step 3: Constraint Enforcement Revision
    prompt3 = f"""Revise this script to enforce strict production rules:
- Remove any self-references to being an AI.
- Remove all emojis.
- Ensure a concise, professional technical tone.

SCRIPT:
{draft_script}
"""
    final_script = llm.invoke(prompt3).content
    print("=== Step 3 Revision Complete ===")
    
    return final_script
```
