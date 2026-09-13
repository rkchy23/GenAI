# Module 8: Self-RAG (Self-Reflective Pipelines)

In this module, we explore Self-RAG (Self-Reflective Retrieval-Augmented Generation). While Corrective RAG relies on external validator modules to critique the draft, Self-RAG internalizes validation by instructing the generator LLM itself to output reflection tokens (critiques) that decide whether to retrieve more context or regenerate the draft.

---

## 1. Self-RAG Internal Critique Flow (Block Diagram)

Below is the module-wise block diagram illustrating how Self-RAG critique loops operate:

```mermaid
graph TD
    UserQuery["User Query"] --> LLM_Decide{"1. Retrieve Decision Layer<br>(Is external context needed?)"}
    
    %% Route 1
    LLM_Decide -->|No| DirectGen["2a. Generate Direct Answer<br>(No retrieval)"]
    DirectGen --> Deliver["Final Output"]
    
    %% Route 2
    LLM_Decide -->|Yes| Pinecone["2b. Multi-Doc Retrieval<br>(Fetch top-k passages)"]
    
    Pinecone --> SelfCritique["3. Generator Critique Layer<br>(Evaluate all passages in parallel)"]
    
    %% Parallel evaluation
    SelfCritique --> IsGrounded{Is Grounded?}
    SelfCritique --> IsUseful{Is Useful?}
    
    IsGrounded -->|Yes| RankPassages["4. Rank & Segment Generator"]
    IsUseful -->|Yes| RankPassages
    
    IsGrounded -->|No| ReRetrieve["5. Expand Search / Re-Retrieve"]
    IsUseful -->|No| ReRetrieve
    
    ReRetrieve --> Pinecone
    
    RankPassages --> Answer["6. Generate Draft Answer"]
    Answer --> CritiqueFinal{"7. Final Answer Critique<br>(Does it satisfy query?)"}
    
    CritiqueFinal -->|Yes| Deliver
    CritiqueFinal -->|No| Answer
```

---

## 2. Core Differences: Self-RAG vs. Corrective RAG

| Feature | Corrective RAG (CRAG) | Self-RAG |
| :--- | :--- | :--- |
| **Validator Location** | External module / heuristics / second model. | Internalized within the generator LLM itself. |
| **Decision Mechanism** | Algorithmic thresholds (rules/NLI score). | Reflection tokens (`[Retrieve]`, `[Grounded]`, `[Utility]`). |
| **Retrieval Timing** | Triggered only when the draft fails validation. | Can decide to retrieve before generating anything. |
| **Control Style** | Heuristic control loops. | Self-reflective prompt instructions. |

---

## 3. Why Self-RAG Exists

1. **Hallucination Reduction**: By forcing the model to rate its own grounding, it becomes significantly more faithful to the source context.
2. **Dynamic Evidence Needs**: Easy questions are answered directly without retrieval (saving token cost and latency), while complex questions trigger retrieval automatically.
3. **Finer Grounding Granularity**: The model critiques its answer sentence-by-sentence, ensuring every claim is backed up.
4. **Enhanced Utility**: Critique tokens ensure the generated response is directly useful to the user, not just factually correct.

---

## 4. Reflection Tokens

In specialized Self-RAG models, the output vocabulary is expanded to include reflection tokens:
- **`[Retrieve]`**: Decides if context is required (`Yes`, `No`, `Continue`).
- **`[Is-Grounded]`**: Rates whether the output text is supported by the context (`Fully`, `Partially`, `No`).
- **`[Is-Useful]`**: Evaluates whether the generated text directly answers the query (`1` to `5` scale).
