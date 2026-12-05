# Module 5: Auto-Improvement Loops with RAGAS

In this module, we construct an **Automated Self-Healing Improvement Loop** that uses live RAGAS evaluation scores to dynamically tune retriever knobs ($k$, hybrid $\alpha$, reranker pools) until quality thresholds are satisfied.

---

## 1. Auto-Improvement Loop Architecture

Static RAG pipelines execute identical fixed parameters regardless of query complexity. An **Auto-Improvement System** evaluates generation quality, ranks candidate configurations across a hyperparameter grid, and selects the optimal combination.

```mermaid
graph TD
    UserQ[User Question] --> Grid["Parameter Grid Generator<br>(Candidates: k=[8,15,24], alpha=[0.3,0.5,0.7])"]
    Grid --> Run1["Candidate 1: top_k=8, alpha=0.5"]
    Grid --> Run2["Candidate 2: top_k=15, alpha=0.3"]
    Grid --> Run3["Candidate 3: top_k=24, alpha=0.3"]

    Run1 & Run2 & Run3 --> RAGASJudge["RAGAS Evaluator Engine<br>(Computes Faithfulness, Relevancy, Recall)"]
    RAGASJudge --> Ranker["Candidate Ranker<br>Tuple Key: (Faithfulness, Relevancy, Recall)"]
    Ranker --> BestCandidate[Select Best Config & Output Optimal Answer]
```

---

## 2. Candidate Selection Ranking Policy

When choosing between pipeline candidates, we apply a strict priority ordering:

1. **Primary Priority (Faithfulness)**: We prioritize answers free of hallucinations (Faithfulness $\ge 0.75$).
2. **Secondary Priority (Answer Relevancy)**: Among faithful answers, we pick the candidate that best answers the query (Relevancy $\ge 0.80$).
3. **Tertiary Priority (Context Recall)**: Finally, we select the candidate with superior knowledge coverage.

$$\text{Rank Key} = (\text{Faithfulness}, \text{Answer Relevancy}, \text{Context Recall})$$

---

## 3. Python Implementation: Automated Tuning Grid Search

The following Python script runs an automated parameter search over candidate retriever configurations ($k$ and $\alpha$), evaluates each candidate using RAGAS, and returns the highest-scoring configuration:

```python
import os
from ragas.evaluation import evaluate
from ragas.metrics import context_recall, faithfulness, answer_relevancy
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# 1. Setup Gemini LLM & Embeddings Judge
gemini_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.0
)

gemini_emb = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=os.environ["GEMINI_API_KEY"]
)

# 2. Evaluation Helper
def evaluate_candidate(question: str, response_text: str, retrieved_docs: list, reference: str) -> dict:
    sample = SingleTurnSample(
        user_input=question,
        response=response_text,
        retrieved_contexts=[d.page_content for d in retrieved_docs],
        reference=reference
    )
    dataset = EvaluationDataset(samples=[sample])
    results = evaluate(
        dataset=dataset,
        metrics=[context_recall, faithfulness, answer_relevancy],
        llm=gemini_llm,
        embeddings=gemini_emb
    )
    return {
        "context_recall": float(results["context_recall"]),
        "faithfulness": float(results["faithfulness"]),
        "answer_relevancy": float(results["answer_relevancy"]),
    }

# 3. Grid Search Execution Function
def auto_tune_rag_pipeline(question: str, reference: str, retriever, rag_chain):
    grid_configs = [
        {"top_k": 8,  "alpha": 0.5},
        {"top_k": 15, "alpha": 0.3},
        {"top_k": 24, "alpha": 0.3},
    ]
    
    candidates = []
    
    for cfg in grid_configs:
        retriever.top_k = cfg["top_k"]
        retriever.alpha = cfg["alpha"]
        
        docs = retriever.get_relevant_documents(question)
        context_str = "\n".join([d.page_content for d in docs])
        ans = rag_chain.invoke({"question": question, "context": context_str})
        
        scores = evaluate_candidate(question, ans, docs, reference)
        
        candidates.append({
            "config": cfg,
            "answer": ans,
            "scores": scores
        })
        print(f"Evaluated Config {cfg}: Scores = {scores}")
        
    # 4. Rank Candidates by (Faithfulness, Relevancy, Recall)
    def rank_key(item):
        s = item["scores"]
        return (round(s["faithfulness"], 4), round(s["answer_relevancy"], 4), round(s["context_recall"], 4))
        
    best_candidate = max(candidates, key=rank_key)
    print("\nSelected Optimal Configuration:", best_candidate["config"])
    print("Optimal Scores:", best_candidate["scores"])
    return best_candidate["answer"]
```
