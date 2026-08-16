# Session 7: Conversational Interfaces with LLMs

# Part 6: What Happens Behind the Scenes in Chat Completion?

---

# Introduction

In the previous parts, we learned:
- How Large Language Models (LLMs) generate text
- How they predict one token at a time
- Different decoding strategies used to select the next token

Now let's answer an interesting question. Imagine you're using ChatGPT.
You type:
```text
My name is Ninja.
```
ChatGPT replies:
```text
Nice to meet you, Ninja! How can I help you today?
```
Later you ask:
```text
What is my name?
```
ChatGPT immediately replies:
```text
Your name is Ninja.
```
At first glance, it appears that ChatGPT has remembered your name. But did it actually remember? Let's understand everything that happens behind the scenes.

---

# Step 1: User Sends a Message

Suppose the user types:
```text
My name is Ninja.
```
When you press **Enter**, your message does **not** go directly to the language model. Instead, the application (ChatGPT, Gemini, Claude, etc.) first wraps your message into a structured object.

Example:
```json
{
    "role": "user",
    "content": "My name is Ninja."
}
```
Notice something important: the application isn't sending plain text. It is sending a structured **message object**.

---

# Why Wrap Messages?

The model needs to know who is speaking and what is being said. Without roles, everything would become plain text. Instead of:
```text
My name is Ninja.
```
the application sends:
```json
{
    "role": "user",
    "content": "My name is Ninja."
}
```
Now the model clearly knows:
- Speaker = User
- Message = My name is Ninja.

---

# Step 2: The Conversation History Is Maintained

Before sending anything to the LLM, the application maintains a complete list of messages. Initially it may look like this:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  }
]
```
Notice that every conversation is simply a list of message objects.

---

# Why Store Conversation History?

Imagine the conversation continues:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
Without previous messages, the assistant would never know who Ninja is. Therefore, the application stores every message.

---

# Step 3: Message List Is Flattened

Language models don't understand JSON objects. They only understand sequences of tokens. Therefore, before sending the conversation, the application converts all message objects into one continuous text prompt.

Example:
```text
System:
You are a helpful assistant.

User:
My name is Ninja.
```
This is called **Flattening**.

---

# Why Flatten Messages?

The underlying language model is still a text generation model. It does not process JSON internally. Instead, the structured messages are converted into one long prompt. Think of it like converting a table into a paragraph before reading it aloud.

---

# Visual Representation

```text
Message Objects ➔ Flatten Conversation ➔ Single Prompt ➔ LLM
```

---

# Step 4: Tokenization

Now the flattened text reaches the tokenizer. Suppose the prompt is:
```text
User:
My name is Ninja.
```
The tokenizer breaks it into tokens.

Example (illustrative only):
| Text | Token |
|---|---:|
| My | 3798 |
| name | 1715 |
| is | 318 |
| Ninja | 92005 |

The exact numbers vary between models, but the idea remains the same.

---

# Why Tokenization?
LLMs don't process English; they process numbers. Therefore, every token becomes a numerical representation before entering the neural network.

---

# Step 5: The LLM Starts Predicting

Now the language model begins its actual job. It receives the complete token sequence. It then predicts the next token. For example, instead of generating `Nice to meet you, Ninja!` all at once, it predicts:
```
Nice ➔ to ➔ meet ➔ you ➔ , ➔ Ninja ➔ ! ➔ How ➔ can ➔ I ➔ help ➔ you ➔ today ➔ ?
```
Every token is generated independently.

---

# Generation Loop

```text
Input Tokens ➔ Predict Next Token ➔ Append Token ➔ Predict Again ➔ Append ➔ Repeat
```
This continues until:
- End of sentence
- Maximum tokens reached
- Stop sequence found

---

# Step 6: Decode Tokens Back into Text

After generation, the token IDs are converted back into readable text.

Example:
```
[345, 992, 1744, 92...] ➔ Nice to meet you, Ninja!
```
This process is called **Decoding**.

---

# Step 7: Assistant Message Is Added to History

The generated response is wrapped again as another message:
```json
{
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
}
```

The conversation history now becomes:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  },
  {
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
  }
]
```

---

# The Conversation Continues

Now suppose the user asks:
```text
What is my name?
```
The application does **NOT** send only this message. Instead, it sends the **entire conversation**:
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "My name is Ninja."
  },
  {
    "role": "assistant",
    "content": "Nice to meet you, Ninja!"
  },
  {
    "role": "user",
    "content": "What is my name?"
  }
]
```

---

# Why Does ChatGPT Remember?

It doesn't. It simply receives the earlier message again. The model sees:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
Since the earlier information is still present, the model correctly predicts:
```text
Your name is Ninja.
```

---

# The Illusion of Memory

To users, this feels like memory. In reality, the model has **no internal memory**. Every request is independent. The application simply resends the previous conversation.

---

# Does the LLM Store Conversations?

No. After generating a response, the model forgets everything. It keeps:
- No memory
- No chat history
- No user profile
- No previous conversation

It only processes whatever is included in the current request.

---

# Where Is the Memory Actually Stored?

The conversation is stored by the application.
Examples:
- ChatGPT stores chat history in OpenAI's application.
- Gemini stores chat history in Google's application.
- Your chatbot may store history in Redis.
- A FastAPI application may store it in PostgreSQL or MongoDB.

The LLM itself stores nothing.

---

# Architecture Diagram

```text
                User
                  │
                  ▼
          Chat Application
                  │
     Stores Conversation History
                  │
                  ▼
       Creates Message List
                  │
                  ▼
        Flattens Messages
                  │
                  ▼
           Tokenizer
                  │
                  ▼
         Large Language Model
                  │
                  ▼
       Predict Tokens One-by-One
                  │
                  ▼
         Decode Tokens
                  │
                  ▼
      Assistant Response
                  │
                  ▼
  Update Conversation History
```

---

# Why Is Conversation History Important?

Without conversation history, every message would look like this:
User:
```text
What is my name?
```
The model would have no idea who you are. But with history:
```text
User: My name is Ninja.
Assistant: Nice to meet you.
User: What is my name?
```
the answer becomes obvious.

---

# Key Insight

The intelligence doesn't come from memory. It comes from **reprocessing the entire conversation** every single time.

---

# Common Misconceptions

### Myth 1: ChatGPT remembers everything forever.
❌ **False.** It only sees the messages included in the current request.

### Myth 2: The LLM stores chat history internally.
❌ **False.** Applications store history. LLMs don't.

### Myth 3: The model learns from every conversation.
❌ **False.** During inference, the model's weights never change. Training and inference are completely different processes.

---

# Interview Questions

### 1. What happens when a user sends a message to ChatGPT?
The application wraps the message into a structured object, adds it to the conversation history, flattens the history into a prompt, tokenizes it, sends it to the LLM, receives generated tokens, decodes them into text, and stores the assistant's response for future turns.

### 2. Why does ChatGPT appear to remember previous messages?
Because the application sends the previous conversation history along with every new request.

### 3. Does an LLM have built-in memory?
No. LLMs are stateless during inference. They only process the input they receive.

### 4. Who stores the conversation history?
The application using the LLM (ChatGPT, Gemini, your FastAPI backend, etc.) stores the conversation history—not the language model itself.

### 5. Why are messages flattened before reaching the model?
Because the underlying LLM processes a sequence of tokens, not structured JSON objects. The application converts the structured conversation into a single prompt before tokenization.

---

# Key Takeaways
- Chat Completion is built on top of standard text generation.
- Every user message is wrapped as a structured object with a **role** and **content**.
- The application maintains the complete conversation history.
- Before reaching the model, the message list is flattened into a single prompt.
- The prompt is tokenized and converted into numerical representations.
- The LLM predicts the response one token at a time.
- Generated tokens are decoded back into readable text.
- The assistant's reply is added to the conversation history.
- The LLM does **not** have real memory; it appears to remember because previous messages are included in every request.

---

# What's Next?

Now that you understand how Chat Completion works internally, the next topic is **Context Management**. You'll learn:
- What is a Context Window?
- Why token limits matter
- How long conversations are managed
- Truncation
- Summarization
- Prioritization
- Building scalable production chatbots
