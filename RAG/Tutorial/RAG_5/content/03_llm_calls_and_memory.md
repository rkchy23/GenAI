# Module 3: LLM Calls and Memory in RAG Pipelines

In this module, we will explore why conversation memory is necessary for RAG systems, how to structure templates to handle multi-turn dialogue, and how to differentiate user inputs from LLM outputs.

---

## 1. Single-Turn RAG vs. Memory-Based RAG

### Single-Turn RAG (Stateless)
```mermaid
graph LR
    User["User Query: 'Tell me about Ashwagandha coffee'"] --> RAG["RAG Search & LLM Response"]
    RAG --> Answer1["Answer: Ashwagandha coffee blends coffee with ashwagandha roots..."]
    
    User2["User Query: 'Compare it with turmeric latte'"] --> RAG2["RAG Search & LLM Response (No Context of 'it')"]
    RAG2 --> Answer2["Answer: I don't know what 'it' refers to..."]
```

### Memory-Based RAG (Stateful)
```mermaid
graph TD
    Query1["User: 'Tell me about Ashwagandha coffee'"] --> LLM["RAG Pipeline"]
    LLM --> Ans1["Assistant: Ashwagandha coffee is..."]
    
    %% Accumulating state
    Ans1 --> History["Conversation History<br>(User: Tell me about... <br>Assistant: Ashwagandha coffee is...)"]
    Query2["User: 'Compare it with turmeric latte'"] --> History
    
    History --> Prompt["Prompt Template<br>(History + New Query + New Context)"]
    Prompt --> LLM2["RAG Pipeline with Memory"]
    LLM2 --> Ans2["Assistant: Comparing Ashwagandha coffee with turmeric latte..."]
```

---

## 2. Moving from Retrieval to Generation

Once relevant passages have been retrieved from the vector database, the system must pass them to the language model. The raw retrieved text alone is not enough, because the model needs structured instructions about how to use it. This is where prompt templates play a critical role. A prompt template acts as a scaffold into which both the current user query and the retrieved context are placed. The model then produces a grounded answer based on this combined input.

The act of calling the LLM with retrieved context is therefore the core of the basic RAG pipeline: a user query is embedded, the vector database returns matching passages, these passages are inserted into a template, and the template is then given to the model.

---

## 3. Prompt Templates as the Bridge

Prompt templates ensure that the retrieved content is interpreted consistently. They also provide rules on how the model should answer, for example instructing it to only use retrieved evidence, to keep answers concise, or to admit when the information is missing. Without such a template, the model may blend retrieved content with its own prior knowledge, which often results in hallucinations.

A simple template with dialogue history might read:

```yaml
You are a knowledgeable assistant. Use the CONTEXT provided to answer the QUESTION.
If the answer is not present, reply: "I don't know from the provided documents."

Conversation so far:
{history}

QUESTION: {query}

CONTEXT:
{context}
```

Here the `{context}` placeholder is filled with the retrieved passages, `{query}` is the latest user question, and `{history}` is the accumulated conversation. This shows how the same template can unify retrieval, query, and memory in one structure.

---

## 4. Incorporating Memory in RAG

A single-turn RAG system can answer questions accurately, but conversations require memory. When the user asks a follow-up such as *“Compare it with turmeric latte,”* the model must remember that *“it”* refers to *Ashwagandha coffee*. To achieve this, the conversation history is maintained as text and is added to the template at every turn.

The memory can be understood in two parts:
1. **Short-term memory**: The ongoing conversation itself, which is re-sent in every prompt under the label “Conversation so far”.
2. **Long-term memory**: Implemented by storing facts or past user preferences in a vector database, so that they can be retrieved just like documents.

---

## 5. Differentiating User and Assistant Text

When sending conversation history back to the LLM, it is important to mark which lines came from the user and which came from the assistant. This prevents the model from confusing its own earlier outputs with new instructions. A simple format is:

```text
User: Tell me about Ashwagandha coffee.
Assistant: Ashwagandha coffee is a modern adaptation...
User: Compare it with turmeric latte.
```

By clearly separating roles, the LLM can treat previous answers as part of the conversation rather than new commands. This explicit labeling is the foundation of dialogue memory.

---

## 6. Re-querying the Vector Database at Each Step

Even though the conversation history is passed along, the vector database is always queried again with the latest user input. This ensures that the model grounds each answer in relevant external knowledge, not only in the dialogue. The pipeline at every turn therefore follows this cycle:
1. Encode the latest user query into an embedding.
2. Retrieve top-k passages from the vector database.
3. Combine retrieved passages with conversation history inside the prompt template.
4. Call the LLM with the full prompt.
5. Output the answer and append it to the conversation history.

This cycle repeats for every question, which means memory (conversation history) and retrieval (fresh documents) are always used together.

---

## 7. Example Implementation

```python
# Example conversation history
history = """
User: Tell me about Ashwagandha coffee.
Assistant: Ashwagandha coffee is a modern adaptation that blends...
"""

# New query
query = "Compare it with turmeric latte"
query_embedding = model.encode(query).tolist()

# Retrieve relevant docs from Pinecone docs namespace
search_results = index.query(
    vector=query_embedding,
    top_k=5,
    include_values=False,
    include_metadata=True
)
contexts = [m['metadata'].get("headings", "") for m in search_results["matches"]]

# Build prompt
def build_prompt(query, contexts, history):
    return f"""
You are a coffee expert assistant. Use the CONTEXT to answer the QUESTION.
If the answer is not in the context, say "I don't know from the provided documents."

Conversation so far:
{history}

QUESTION: {query}

CONTEXT:
{"\n\n".join(contexts)}
"""

prompt = build_prompt(query, contexts, history)

# Call Gemini LLM
response = model_gemini.generate_content(prompt)
print("Answer:\n", response.text)
```

---

## 8. Key Takeaways

Calling the LLM with retrieved context is the heart of a RAG system. Adding memory makes the pipeline conversational and context-aware. Prompt templates serve as the bridge, ensuring that user queries, assistant answers, retrieved documents, and conversation history are clearly separated and consistently interpreted. At every turn, the system relies both on the vector database for grounding and on structured memory for continuity.
