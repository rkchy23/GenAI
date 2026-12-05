# Module 7: Advanced System Scenarios: Corrective, Adaptive & Memory RAG

In this module, we examine three production RAG architectures: **Corrective RAG** (zero-hallucination compliance), **Adaptive RAG** (intent-driven planner), and **Memory-RAG** (dual preference & document retrieval).

---

## 1. Scenario 1: Corrective RAG (Policy & Compliance)

* **Use Case**: Legal, financial, compliance, or internal corporate policy assistants.
* **Requirement**: Zero tolerance for hallucinations. Prefer safe refusal ("I don't know") over speculative guessing.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Controller as Corrective Controller
    participant Ret as Retriever
    participant LLM as LLM Generator
    participant Judge as RAGAS Judge

    User->>Controller: Query: "What is refund window?"
    Controller->>Ret: Fetch candidate docs (k=8, alpha=0.4)
    Ret-->>Controller: Top-8 Chunks
    Controller->>LLM: Generate Answer with strict prompt
    LLM-->>Controller: Draft Answer
    Controller->>Judge: Check Faithfulness
    alt Faithfulness >= 0.80
        Judge-->>Controller: Pass
        Controller-->>User: Deliver Answer
    else Faithfulness < 0.80
        Judge-->>Controller: Fail
        Controller->>LLM: Pass 2 Repair: "Rewrite strictly from context"
        LLM-->>Controller: Repaired Answer
        Controller->>Judge: Re-evaluate Faithfulness
        alt Repaired Score >= 0.80
            Judge-->>Controller: Pass
            Controller-->>User: Deliver Repaired Answer
        else Still Unfaithful
            Controller->>User: Deliver Safe Fallback ("I don't know from context.")
        end
    end
```

### Python Implementation: Corrective RAG Controller
```python
def corrective_rag_controller(question: str, retriever, rag_chain, judge_fn) -> str:
    # 1. Primary Retrieval & Generation
    retriever.top_k, retriever.alpha = 8, 0.4
    docs = retriever.get_relevant_documents(question)
    context_str = "\n".join([d.page_content for d in docs])
    answer = rag_chain.invoke({"question": question, "context": context_str})
    
    # 2. Evaluate Faithfulness
    f_score = judge_fn(question, answer, docs)
    if f_score >= 0.80:
        return answer
        
    # 3. Corrective Step: Trigger Rewrite Repair
    print("Faithfulness failed. Triggering corrective repair...")
    repair_prompt = f"Rewrite this answer strictly using ONLY the context below. Remove any unverified claims.\nCONTEXT:\n{context_str}\nDRAFT:\n{answer}"
    repaired_answer = rag_chain.llm.invoke(repair_prompt).content
    
    if judge_fn(question, repaired_answer, docs) >= 0.80:
        return repaired_answer
        
    # 4. Secondary Corrective Step: Expand Search
    retriever.top_k, retriever.alpha = 16, 0.3
    docs_expanded = retriever.get_relevant_documents(question)
    expanded_context = "\n".join([d.page_content for d in docs_expanded])
    ans_expanded = rag_chain.invoke({"question": question, "context": expanded_context})
    
    if judge_fn(question, ans_expanded, docs_expanded) >= 0.80:
        return ans_expanded
        
    return "I don't have enough supported information in the provided policy documents."
```

---

## 2. Scenario 2: Adaptive RAG (Analyst & Research Assistant)

* **Use Case**: Research bots handling both broad comparative questions ("Compare turmeric vs saffron coffee") and narrow numeric queries ("Brewing temperature for espresso").

```mermaid
graph TD
    UserQ[User Question] --> Planner{"Intent Planner"}
    Planner -->|Broad Query 'compare/vs/guide'| BroadConfig["Broad Plan:<br>- k = 40, alpha = 0.35<br>- Enable MMR & Compression<br>- Context Budget = 1500 tokens"]
    Planner -->|Numeric Query 'temperature/ratio/dates'| NumConfig["Numeric Plan:<br>- k = 20, alpha = 0.70<br>- Disable Compression<br>- Preserve exact units"]
    
    BroadConfig & NumConfig --> Execute[Execute Retrieval & Generation]
    Execute --> Validate{"Faithfulness >= 0.70?"}
    Validate -->|Yes| Output[Deliver Answer]
    Validate -->|No| WidenPlan["Widen Evidence Plan:<br>Raise k by +16, retry once"]
    WidenPlan --> Output
```

### Python Implementation: Adaptive RAG Planner
```python
def adaptive_rag_planner(question: str):
    ql = question.lower()
    is_broad   = any(w in ql for w in ["compare", "vs", "guide", "pros", "cons", "overview"])
    is_numeric = any(ch.isdigit() for ch in ql) or ":" in ql
    
    if is_broad:
        return {"k": 40, "alpha": 0.35, "use_mmr": True,  "compress": True}
    if is_numeric:
        return {"k": 20, "alpha": 0.70, "use_mmr": False, "compress": False}
        
    return {"k": 28, "alpha": 0.35, "use_mmr": True, "compress": True}
```

---

## 3. Scenario 3: Memory-RAG (Personal Assistant)

* **Use Case**: Personalized assistants retrieving both **User Preferences** (Memory index) and **Document Knowledge** (Corpus index).

```mermaid
graph TD
    UserQ["User Question: 'Suggest a coffee for me'"] --> DualRetrieve{"Dual Retrieval Engine"}
    DualRetrieve -->|Fetch User Prefs| MemIdx["Memory Store<br>(k=3, user_id='user_123')"]
    DualRetrieve -->|Fetch Coffee Docs| DocIdx["Document Store<br>(k=16, alpha=0.35)"]
    
    MemIdx --> MemBlock["Memory Block: 'User avoids dairy'"]
    DocIdx --> DocBlock["Context Block: 'Turmeric latte recipe'"]
    
    MemBlock & DocBlock --> Prompt["Prompt Assembly:<br>Separate MEMORY from CONTEXT.<br>Require citations ONLY for CONTEXT."]
    Prompt --> LLM[LLM Generation]
    LLM --> GroundCheck{"Verify Faithfulness against CONTEXT only"}
    GroundCheck --> FinalAns[Deliver Personalized Answer]
```
