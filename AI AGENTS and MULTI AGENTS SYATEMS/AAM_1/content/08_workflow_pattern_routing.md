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
# Module 8: Workflow Pattern: Routing

In this module, we examine the **Routing Workflow Pattern**—an architecture where an initial intent classifier routes incoming user requests to specialized processing pipelines tailored for specific categories.

---

## 1. The Problem with Generic One-Size-Fits-All Prompts

Attempting to process all user requests using a single generic prompt leads to mediocre outputs. For example, a video script request for *"Python Functions"* requires clear educational explanations, whereas a request for *"Big Wave Surfing"* demands high-energy entertainment storytelling.

```mermaid
graph TD
    UserQ[User Input Topic] --> Router{"LLM Intent Router<br>(Categorize Topic)"}
    
    Router -->|Educational| EduPipe["Educational Pipeline<br>(Clear concepts & code examples)"]
    Router -->|Entertainment| EntPipe["Entertainment Pipeline<br>(High-energy & cultural hooks)"]
    Router -->|Comedy| ComPipe["Comedy Pipeline<br>(Humor, timing & punchlines)"]
    Router -->|Reviews| RevPipe["Review Pipeline<br>(Decisive pros/cons & verdict)"]

    EduPipe & EntPipe & ComPipe & RevPipe --> FinalOutput[Specialized Generated Script]
```

---

## 2. Content Genre Routing Matrix

| Genre Category | Script Objective | Specialized Prompt Strategy |
| :--- | :--- | :--- |
| **Educational** | Transform complex technical topics into digestible insights. | Clear step-by-step explanations, code snippets, relatable analogies. |
| **Entertainment** | Create high-energy, culturally relevant content. | Fast pacing, trendy hooks, insider cultural insights. |
| **Comedy** | Subvert expectations with sharp timing. | Unexpected punchlines, clever observations, humorous scenarios. |
| **Reviews** | Provide decisive, experience-based evaluations. | Specific pros/cons lists, direct comparisons, final buyer verdict. |
| **Storytelling** | Build emotional connection through narrative arcs. | Vivid sensory details, strategic pacing, personal vulnerability. |

---

## 3. How Routing Architecture Functions

1. **Categorization Step**: An initial lightweight classifier call sends the user request to the LLM to classify it into one of the predefined genres.
2. **Specialized Pipeline Dispatch**: The output category determines which dedicated prompt template and toolset processes the request.
3. **Single Pipeline Execution**: Unlike parallelization, the user input is dispatched to **exactly one specialized pipeline**, eliminating waste.

---

## 4. Python Implementation: Intent Classifier Router Workflow

```python
import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.2
)

# Specialized Prompt Templates
TEMPLATES = {
    "Educational": "Develop a clear, engaging EDUCATIONAL script for topic: {topic}. Use relatable analogies and step-by-step explanations.",
    "Entertainment": "Write a high-energy, ENTERTAINMENT script for topic: {topic}. Use trendy language, fast pacing, and strong hooks.",
    "Reviews": "Write a decisive REVIEW script for topic: {topic}. Highlight top 3 pros and cons, and give a final verdict."
}

def routing_script_workflow(topic: str) -> str:
    # 1. Step 1: Categorize Topic
    router_prompt = f"""Categorize this topic into EXACTLY ONE category from: [Educational, Entertainment, Reviews].
TOPIC: {topic}

Return ONLY the category name.
"""
    category = llm.invoke(router_prompt).content.strip()
    print(f"Router Decision: Category = '{category}'")
    
    # 2. Step 2: Route to Specialized Pipeline
    selected_template = TEMPLATES.get(category, TEMPLATES["Educational"])
    pipeline_prompt = selected_template.format(topic=topic)
    
    # 3. Step 3: Execute Specialized Generation
    final_script = llm.invoke(pipeline_prompt).content
    return final_script
```
