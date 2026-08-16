# Session 7: Conversational Interfaces with LLMs

# Part 9: Context Window — How Much Can an LLM Remember?

---

# Introduction

In the previous sections, we learned that Large Language Models (LLMs) do **not** have permanent memory. Instead, every API request contains the previous conversation, allowing the model to generate context-aware responses.

This raises an important question:
> **If every conversation is sent back to the model, how much of it can the model actually read?**

Can we send 10 messages? 100 messages? An entire book? A complete source code repository? The answer depends on one of the most important concepts in LLMs:
> **The Context Window**

Understanding the Context Window is essential for building scalable AI applications.

---

# A Simple Analogy: The Whiteboard

Imagine you and your friend are communicating through a whiteboard. You write a message. Your friend reads it and writes a reply. Then you write another message. The conversation continues.

However, the whiteboard has limited space. Eventually, new messages replace older ones:

```
-----------------------------------------
Message 7
Message 8
Message 9
Message 10
-----------------------------------------
```

Messages 1–6 are no longer visible. Now suppose you ask: "Do you remember what I asked at the beginning?" Your friend replies: "I can't see it anymore. Please remind me."

This is exactly how a Large Language Model works.

---

# What Is a Context Window?

A **Context Window** is the maximum amount of information (measured in tokens) that a language model can process in a single request. It includes **everything** sent to the model:
- System messages
- User messages
- Assistant messages
- Code
- Documents
- Formatting
- Punctuation
- Spaces

Everything consumes tokens.

---

## Definition
> A Context Window is the maximum number of tokens an LLM can "see" and reason over during one inference request.

---

# Visual Representation

```text
Entire Conversation 
        │
        ▼
 Context Window
┌────────────────────────────┐
│ System Message             │
│ User Message               │
│ Assistant Reply            │
│ User Message               │
│ Assistant Reply            │
│ User Message               │
└────────────────────────────┘
        │
        ▼
   Language Model 
        │
        ▼
    Response
```
Only the content inside the window is visible to the model.

---

# What Are Tokens?

Before understanding Context Windows, we need to understand **tokens**. LLMs do not process words; they process tokens.

Example Sentence:
```text
ChatGPT is amazing.
```
Possible tokens:
```
Chat
GPT
is
amazing
.
```

Another example:
```text
FastAPI is awesome.
```
Possible tokens:
```
Fast
API
is
awesome
.
```
Different models tokenize text differently, but the basic concept remains the same.

---

# Everything Consumes Tokens

Many developers assume only the user's message counts. Actually, all of these consume tokens:
- System instructions
- User messages
- Assistant responses
- Code
- JSON
- Markdown
- Spaces
- Punctuation

Example:
```text
You are a helpful assistant.
```
Even this instruction occupies tokens.

---

# What Happens When the Context Window Is Full?

Suppose a model supports `8,000 tokens`. Now imagine your prompt contains `9,500 tokens`. The model cannot process everything. Older parts of the conversation are removed. This is why long conversations sometimes appear to "forget" earlier information.

---

# Example

Imagine this conversation:
```text
User: My favorite language is Python.
Assistant: Great!
...
(Several hundred messages later)
User: What's my favorite language?
```
If the first message has already fallen outside the context window, the model cannot answer correctly. It may respond: "I'm sorry. Could you remind me?" The model isn't broken; it simply cannot "see" the earlier message anymore.

---

# Does This Mean the Model Has Memory?

No. The Context Window is **not memory**. Think of it as a temporary reading area. The model reads the current window once, generates a response, and then forgets everything.

---

# Memory vs Context Window

| Memory | Context Window |
|---|---|
| Permanent | Temporary |
| Stores information | Only reads current input |
| Exists after conversation | Disappears after response |
| Human brain | Temporary reading space |

---

# Analogy: Reading a Scroll

Imagine someone hands you a scroll. You read the entire scroll, answer a question, and then the scroll is taken away. The next time someone asks another question, they must hand you the scroll again. That is exactly how an LLM works.

---

# Why Context Window Matters

The Context Window directly affects conversation length, document summarization, code analysis, AI agents, chatbots, and RAG systems. Larger context windows allow the model to process much more information in a single request.

Example:
Suppose you're analyzing a 300-page PDF, a GitHub repository, a legal contract, or medical records. A larger context window allows the model to process more of this information at once.

---

# Context Window Sizes of Popular Models

The table below shows approximate maximum context windows for several popular language models.

| Model | Maximum Context Window |
|---|---:|
| GPT-3.5 Turbo | 16,000 tokens |
| GPT-4 (Standard) | 8,192 tokens |
| GPT-4 (32K Variant) | 32,768 tokens |
| GPT-4 Turbo | 128,000 tokens |
| GPT-4o | 128,000 tokens |
| Gemini 1.5 Pro | 128,000 tokens (up to 1M in some versions) |
| Gemini 2.0 / 2.5 Pro | 1,000,000 tokens |
| Claude 3.5 Sonnet | 200,000 tokens |
| Llama 3 | 1,000,000+ tokens |

> [!NOTE]
> Context window sizes evolve over time as providers release newer models.

---

# Why Larger Context Windows Are Useful

Large context windows make it possible to process entire books, large PDF documents, long conversations, multiple source code files, research papers, and legal documents without splitting them into smaller pieces.

## Benefits of Large Context Windows
- ✔ Long conversations
- ✔ Better reasoning
- ✔ Less context loss
- ✔ Fewer summarization steps
- ✔ Improved document understanding
- ✔ Better coding assistants

## Challenges of Large Context Windows
Even though larger context windows are powerful, they also introduce trade-offs:
- Higher API cost
- Increased latency
- Larger prompts
- More tokens to process

Just because a model **can** process one million tokens doesn't always mean it **should**.

---

# Small Context Windows

Models with smaller context windows require more careful prompt engineering. As conversations become longer, developers must decide what should stay, what should be removed, and what should be summarized.

Example:
Suppose your chatbot has handled 80 messages. Should all 80 be sent again? Probably not. Instead, developers typically send recent conversation, user preferences, and important facts. Older, less relevant information is removed.

---

# Large vs Small Context Windows

| Large Context Window | Small Context Window |
|---|---|
| Handles long documents | Better for short conversations |
| Less summarization required | Requires careful prompt management |
| Better long-term context | Older messages are removed sooner |
| Higher token cost | Lower token cost |

---

# Real-World Example

Imagine you're building a customer support chatbot.
Conversation begins:
```text
Customer: My internet is slow.
```
Thirty minutes later:
```text
Customer: Can you also check my billing?
```
If the first complaint has already fallen outside the context window, the assistant may ask: "Could you explain your issue again?" Not because it forgot, but because the original message is no longer inside the Context Window.

---

# Why Context Management Becomes Important

Once conversations become long, developers must manage the Context Window carefully. Typical questions include:
- Which messages should remain?
- Which messages can be removed?
- Which messages should be summarized?

These techniques are called **Context Management Strategies**. We'll explore them in the next section.

---

# Best Practices
- ✔ Keep important system prompts.
- ✔ Keep user preferences.
- ✔ Keep recent messages.
- ✔ Remove irrelevant conversation.
- ✔ Monitor token usage.
- ✔ Summarize long conversations.
- ✔ Stay within the model's context limit.

---

# Interview Questions

### 1. What is a Context Window?
A Context Window is the maximum number of tokens a language model can process in a single request.

### 2. Is a Context Window the same as memory?
No. A Context Window is temporary. It only contains the information sent with the current request.

### 3. What happens if the Context Window limit is exceeded?
Older messages are removed or ignored because the model cannot process more tokens than its maximum limit.

### 4. Why do long conversations sometimes appear to lose context?
Earlier messages fall outside the Context Window, so the model can no longer "see" them.

### 5. Why are larger Context Windows useful?
They allow models to process longer conversations, large documents, bigger codebases, and more contextual information without splitting the input.

---

# Key Takeaways
- A Context Window defines how much information an LLM can process in one request.
- Context Windows are measured in **tokens**, not words.
- Everything in the prompt consumes tokens.
- The Context Window is **not** memory.
- When the Context Window becomes full, older messages are no longer visible to the model.
- Larger Context Windows enable better long-document reasoning but typically increase cost and latency.
- Efficient Context Management is essential for production AI systems.

---

# What's Next?

In **Part 10**, we'll explore **Context Management Strategies**, including summarization, truncation, prioritization, and embedding-based relevance scoring. These techniques help build scalable, cost-efficient, and context-aware AI applications while staying within the model's Context Window.
