"""
01_ragas_evaluation_baseline.py
-------------------------------
Demonstrates:
1. Setting up a baseline RAG pipeline.
2. Executing RAGAS evaluation (Context Recall, Precision, Faithfulness, Answer Relevancy).
3. Using Google Gemini as the evaluation judge.
"""

import os
os.environ["GIT_PYTHON_REFRESH"] = "quiet"

from ragas.evaluation import evaluate
from ragas.metrics import context_recall, context_precision, faithfulness, answer_relevancy
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

# 1. Instantiate Gemini LLM & Embedding Evaluation Judges
gemini_llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=os.environ.get("GEMINI_API_KEY", "mock_key_for_compile"),
    temperature=0.0
)

gemini_emb = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=os.environ.get("GEMINI_API_KEY", "mock_key_for_compile")
)

# 2. Build Evaluation Sample
sample = SingleTurnSample(
    user_input="What is Ashwagandha coffee and how does it taste?",
    response="Ashwagandha coffee is an adaptogenic beverage infused with ashwagandha root extract. It has an earthy and slightly bitter flavor profile [S1].",
    retrieved_contexts=[
        "Ashwagandha coffee blends roasted coffee beans with powdered ashwagandha root, creating an earthy, slightly bitter brew with stress-relieving adaptogenic benefits."
    ],
    reference="Ashwagandha coffee is infused with ashwagandha root and tastes earthy, slightly bitter, with adaptogenic calming effects."
)

dataset = EvaluationDataset(samples=[sample])

print("Sample prepared for RAGAS evaluation:")
print("User Query :", sample.user_input)
print("Response   :", sample.response)

# 3. Execution Function Wrapper
def run_baseline_evaluation():
    results = evaluate(
        dataset=dataset,
        metrics=[context_recall, context_precision, faithfulness, answer_relevancy],
        llm=gemini_llm,
        embeddings=gemini_emb
    )
    print("\nRAGAS Baseline Evaluation Scores:\n", results)
    return results

if __name__ == "__main__":
    print("Run run_baseline_evaluation() with valid GEMINI_API_KEY to evaluate live scores.")
