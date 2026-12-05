# Module 2: Offline Evaluation Metrics & Ground Truth

In this module, we examine **Offline RAG Metrics**—evaluations performed during testing, regression benchmarking, and release validation using annotated ground-truth reference datasets.

---

## 1. Offline Metrics Overview

Offline evaluation compares RAG pipeline outputs against an established **ground-truth reference answer**. Because reference answers are available during testing, we can compute exact coverage, focus, and semantic correctness scores.

```mermaid
graph TD
    subgraph Test Case [Test Case Inputs]
        Q[User Query]
        GT[Ground Truth Reference Answer]
    end

    subgraph RAG Execution [RAG Pipeline Execution]
        Q --> Ret[Retriever] --> Chunks[Retrieved Contexts]
        Chunks & Q --> LLM[LLM Generator] --> Answer[Generated Answer]
    end

    subgraph Offline Metrics [Offline RAGAS Metrics]
        Chunks & GT --> CR["1. Context Recall<br>(Did chunks cover all facts in GT?)"]
        Chunks & GT --> CP["2. Context Precision<br>(Ratio of truly relevant chunks)"]
        Answer & GT --> AC["3. Answer Correctness<br>(Semantic match to GT)"]
    end
```

---

## 2. Detailed Breakdown of Offline Metrics

### 1. Context Recall
* **Definition**: Evaluates whether the retrieved context contains all the necessary facts present in the ground-truth reference answer.
* **Score**: $0.0$ to $1.0$. A score of $1.0$ indicates that the retriever successfully fetched all supporting evidence.
* **Actionable Tuning**: If Context Recall is low, increase $k$ (e.g., $8 \rightarrow 15$), lower hybrid search $\alpha$ towards dense semantic matching, or add Multi-Query expansion.

### 2. Context Precision
* **Definition**: Measures the proportion of retrieved chunks that are actually relevant to answering the query.
* **Score**: $0.0$ to $1.0$. High precision means concise, noise-free context.
* **Actionable Tuning**: If Context Precision is low, add a cross-encoder reranker, reduce $k$, or apply metadata filtering.

### 3. Answer Correctness / Semantic Similarity
* **Definition**: Measures how closely the generated answer matches the ground-truth reference answer in semantic meaning (beyond simple string matching).
* **Actionable Tuning**: If correctness is low but recall is high, tighten LLM prompt grounding ("Answer ONLY from CONTEXT") and lower temperature.

---

## 3. 5 Methods to Obtain Ground-Truth Datasets

```mermaid
mindmap
  root((Ground Truth Sources))
    Manual Gold Standard
      Human annotators write ideal reference answers
      High quality, slow to scale
    Corpus Extraction
      Extract source passages directly from trusted docs
      Fast & automated, requires normalization
    LLM-as-Judge Generation
      Prompt trusted LLM to generate gold answers from docs
      Scalable, risk of model drift
    Public Benchmarks
      Standard QA sets e.g. HotpotQA, SQuAD
      Comparable, may lack domain specificity
    Majority Voting
      Ensemble multiple LLM outputs & cluster
      Reduces single-annotator bias
```

---

## 4. Python Implementation: Offline Evaluation with Gemini Judge

The following Python script evaluates a test sample for Context Recall, Context Precision, and Answer Relevancy using Google Gemini as the evaluation judge:

```python
import os
os.environ["GIT_PYTHON_REFRESH"] = "quiet"

from ragas.evaluation import evaluate
from ragas.metrics import context_recall, context_precision, answer_relevancy
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# 1. Configure Gemini Evaluation Judge
gemini_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ["GEMINI_API_KEY"],
    temperature=0.0
)

gemini_emb = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=os.environ["GEMINI_API_KEY"]
)

# 2. Construct Evaluation Sample
sample = SingleTurnSample(
    user_input="What is Ashwagandha coffee and how does it taste?",
    response="Ashwagandha coffee is an adaptogenic beverage infused with ashwagandha root. It tastes earthy and slightly bitter [S1].",
    retrieved_contexts=[
        "Ashwagandha coffee blends roasted coffee beans with ashwagandha root extract, yielding an earthy and slightly bitter flavor profile with calming benefits."
    ],
    reference="Ashwagandha coffee is infused with ashwagandha root and tastes earthy, slightly bitter, with adaptogenic calming effects."
)

dataset = EvaluationDataset(samples=[sample])

# 3. Execute Offline RAGAS Evaluation
results = evaluate(
    dataset=dataset,
    metrics=[context_recall, context_precision, answer_relevancy],
    llm=gemini_llm,
    embeddings=gemini_emb
)

print("Offline Evaluation Results:\n", results)
```
