# Module 7: Prompt Engineering & Response Verification

In this module, we will explore prompt templating in LangChain, structured parsing (text vs. JSON), token streaming, citation validation, and automated verification/repair workflows.

---

## 1. Response Verification & Repair Flow (Block Diagram)

Below is the flowchart showing how generated answers are automatically checked and repaired:

```mermaid
graph TD
    UserQ["User Query"] --> DraftPrompt["1. Assemble Prompt Template<br>(ChatPromptTemplate)"]
    DraftPrompt --> LLM_Draft["2. Draft Answer Generator<br>(Gemini-1.5-Flash)"]
    
    %% Verification
    LLM_Draft -->|Produce Draft Answer| Verifier{"3. Validator Module<br>(Evaluates grounding & citations)"}
    
    Verifier -->|Check passed: Grounded| Deliver["4a. Deliver Final Answer to User"]
    
    Verifier -->|Check failed: Flawed claims / Missing cites| Repair{"4b. Trigger Repair Module<br>(Refining Prompt)"}
    Repair -->|Corrected prompt payload| LLM_Repair["5. Regenerate Corrected Answer"]
    LLM_Repair --> Deliver
```

---

## 2. Abstractions and Patterns

### 2.1 Chat Prompt Templates
LangChain handles multi-message setups (system instructions, conversation history placeholder, context blocks, and user inputs) using `ChatPromptTemplate`.

```python
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Answer ONLY using the provided CONTEXT. Cite sources like [S1], [S2]."),
    MessagesPlaceholder(variable_name="history"),
    ("system", "CONTEXT:\n{context}"),
    ("human", "{question}")
])

# Assemble standard LCEL runnable chain
chain = prompt | llm | StrOutputParser()
```

### 2.2 Structured JSON Parsing
`JsonOutputParser` prompts the LLM to output a valid JSON string and parses it into a Python dictionary.

```python
from langchain_core.output_parsers import JsonOutputParser

json_parser = JsonOutputParser()
format_instructions = json_parser.get_format_instructions()

json_prompt = ChatPromptTemplate.from_messages([
    ("system", "Return ONLY a JSON object with keys: `answer` (string), `citations` (array), `confidence` (0..1)."),
    MessagesPlaceholder("history"),
    ("system", "FORMAT:\n{format_instructions}"),
    ("human", "{question}")
])

json_chain = json_prompt | llm | json_parser
```

### 2.3 Streaming
Streaming outputs tokens incrementally as the LLM generates them, which reduces perceived latency in chat interfaces.

```python
# Streaming text tokens to console
runnable = prompt | llm
for chunk in runnable.stream({"history": history, "context": context_str, "question": query}):
    content = getattr(chunk, "content", str(chunk))
    print(content, end="", flush=True)
```

---

## 3. Citation Validation & Self-Check Loop

We verify generated answers against these criteria:
1. **Citation Format Verification**: Checks that all citations match valid document indexes (e.g. `[S1]`, `[S2]`).
2. **Automated Verification Chain**: Asks the LLM to check if all claims in the draft are grounded in the context.
3. **Triggered Self-Repair Chain**: If validation fails, it generates a repair prompt to rewrite the answer, removing or correcting ungrounded statements.

```python
import re

# Simple citation regex checker
def has_valid_citations(text: str, doc_count: int) -> bool:
    found_ids = re.findall(r"\[S(\d+)\]", text or "")
    return bool(found_ids) and all(1 <= int(idx) <= doc_count for idx in found_ids)
```

### Automated Verifier Implementation (JSON)

```python
# Verifier Chain to critique draft groundedness
verifier_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a verifier. Rate DRAFT_ANSWER grounding against CONTEXT. "
               "Return JSON with keys: `supported` (bool), `problems` (list of strings), `needs_repair` (bool)."),
    ("system", "CONTEXT:\n{context}"),
    ("human", "QUESTION:\n{question}\n\nDRAFT_ANSWER:\n{answer}\n\n{format_instructions}")
])
verifier_chain = verifier_prompt | llm | JsonOutputParser()

# Repair Chain
repair_prompt = ChatPromptTemplate.from_messages([
    ("system", "Correct the DRAFT_ANSWER so that every claim is grounded in CONTEXT. Remove unsupported claims."),
    ("system", "CONTEXT:\n{context}"),
    ("human", "QUESTION:\n{question}\n\nDRAFT_ANSWER:\n{answer}\n\nVerifier flagged:\n{problems}\n\nRewrite answer.")
])
repair_chain = repair_prompt | llm | StrOutputParser()
```
