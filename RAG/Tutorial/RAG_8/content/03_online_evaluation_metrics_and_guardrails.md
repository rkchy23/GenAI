# Module 3: Online Evaluation Metrics & Runtime Guardrails

In this module, we examine **Online RAG Metrics**—evaluations performed dynamically on live production traffic where reference ground-truth answers are unavailable.

---

## 1. Online Evaluation Paradigm

In production, users ask novel questions for which no pre-labeled reference answers exist. Online evaluation relies on consistency and cross-entailment checks between the **User Query**, **Retrieved Context**, and **Generated Answer**.

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant App as RAG Application
    participant Ret as Retriever
    participant LLM as LLM Generator
    participant Judge as RAGAS Online Judge

    User->>App: Input Question
    App->>Ret: Fetch Context Chunks
    Ret-->>App: Retrieved Context
    App->>LLM: Generate Draft Answer
    LLM-->>App: Draft Answer
    App->>Judge: Score Faithfulness & Relevancy (No reference needed)
    alt Faithfulness >= 0.75 & Relevancy >= 0.80
        Judge-->>App: Pass Guardrail
        App-->>User: Deliver Answer
    else Faithfulness < 0.75
        Judge-->>App: Fail Guardrail (Hallucination Risk)
        App->>LLM: Trigger Self-Corrective Repair
        LLM-->>App: Grounded Repaired Answer
        App-->>User: Deliver Repaired Answer
    end
```

---

## 2. Core Online Metrics Breakdown

### 1. Faithfulness (Hallucination Detector)
* **Definition**: Measures whether every claim in the generated response is entailed by the retrieved context.
* **Calculation**: Breaks the answer into atomic statements and verifies statement support against context chunks.
* **Target**: Should be $\ge 0.75$ in production. If low, the model is fabricating information.

### 2. Answer Relevancy
* **Definition**: Measures whether the response directly addresses the user's input query without introducing off-topic tangents.
* **Target**: Should be $\ge 0.80$. High faithfulness with low relevancy indicates a response that is true to context but ignores the user's specific question.

### 3. Context Utilization
* **Definition**: Scores the fraction of retrieved context chunks that actively contributed to supporting the final answer.
* **Target**: Low utilization indicates over-fetching redundant chunks, increasing API cost and latency.

---

## 3. Production Runtime Guardrail Strategies

```mermaid
graph TD
    UserQ[User Question] --> Pipeline[Generate RAG Response]
    Pipeline --> Score{"RAGAS Online Judge<br>Compute Faithfulness"}
    Score -->|Score >= 0.75| Pass[Deliver Response to User]
    Score -->|Score < 0.75| RetryDecision{"Attempt Counter < 2?"}
    RetryDecision -->|Yes| Strategy1["Strategy A: Self-Corrective Prompting<br>('Rewrite strictly from context')"]
    RetryDecision -->|No| Strategy2["Strategy B: Retry with Expanded Context<br>(Raise top_k: 8 -> 16, relax filters)"]
    Strategy1 & Strategy2 --> Pipeline
    RetryDecision -->|Exceeded Retries| Fallback["Deliver Fallback Answer:<br>'I don't have enough information in the provided documents.'"]
```

---

## 4. Python Implementation: Live Guardrail Loop with Fallback

The following code demonstrates a production guardrail controller that evaluates Faithfulness on live requests and triggers adaptive context expansion or fallback upon failure:

```python
import os
from ragas.evaluation import evaluate
from ragas.metrics import faithfulness
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from langchain_google_genai import ChatGoogleGenerativeAI

gemini_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.0
)

def evaluate_faithfulness(question: str, response: str, contexts: list) -> float:
    sample = SingleTurnSample(
        user_input=question,
        response=response,
        retrieved_contexts=contexts,
        reference=None  # No reference required for online metrics
    )
    dataset = EvaluationDataset(samples=[sample])
    results = evaluate(dataset=dataset, metrics=[faithfulness], llm=gemini_llm)
    return float(results["faithfulness"])

def production_guardrail_controller(question: str, rag_chain, retriever) -> str:
    # 1. First Pass Retrieval & Generation
    docs = retriever.get_relevant_documents(question)
    contexts = [d.page_content for d in docs]
    answer = rag_chain.invoke({"question": question, "context": "\n".join(contexts)})
    
    # 2. Online Guardrail Check
    score = evaluate_faithfulness(question, answer, contexts)
    print(f"Initial Faithfulness Score: {score:.2f}")
    
    if score >= 0.75:
        return answer
        
    # 3. Fallback / Repair Strategy: Expand retrieval context
    print("Faithfulness below threshold. Retrying with expanded context...")
    retriever.top_k = 16
    expanded_docs = retriever.get_relevant_documents(question)
    expanded_contexts = [d.page_content for d in expanded_docs]
    
    repaired_answer = rag_chain.invoke({"question": question, "context": "\n".join(expanded_contexts)})
    repaired_score = evaluate_faithfulness(question, repaired_answer, expanded_contexts)
    print(f"Repaired Faithfulness Score: {repaired_score:.2f}")
    
    if repaired_score >= 0.75:
        return repaired_answer
        
    return "I don't have enough supported information in the provided documents to answer accurately."
```
