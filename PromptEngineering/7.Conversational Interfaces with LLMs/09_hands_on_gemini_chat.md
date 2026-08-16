# Session 7: Conversational Interfaces with LLMs

# Part 8: Hands-on Session — Building a Multi-turn Chat with Gemini

---

# Objective

In this hands-on session, we will learn how to build a real conversational AI using the **Google Gemini SDK**. By the end of this section, you will understand:
- How to initialize the Gemini client
- How to send a single prompt
- Why single prompts have no memory
- How to create a multi-turn chat session
- How Gemini maintains conversation context
- How to inspect the conversation history
- What actually happens behind the scenes

---

# Prerequisites

Before running the examples, make sure you have:
- Python 3.10+
- Google Gemini API Key
- Google GenAI SDK installed

Install the SDK:
```bash
pip install google-genai
```

---

# Step 1: Import the Gemini SDK

```python
from google import genai
```
This imports Google's official Gemini SDK, which allows Python applications to communicate with Gemini models.

---

# Step 2: Create the Gemini Client

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)
```
Replace `YOUR_API_KEY` with your actual Gemini API key. This client will be responsible for communicating with Google's servers.

---

# Single Prompt Example

Let's first use Gemini like a traditional Text Completion model.

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="How does AI work?"
)

print(response.text)
```

---

# Output

Example:
```text
Artificial Intelligence (AI) works by enabling computers to learn patterns from data, make predictions, and perform tasks that typically require human intelligence.
```

---

# Observation

This works perfectly. However, if we immediately ask another question: "Can you explain it more simply?" using another `generate_content()` call, Gemini treats it as a **brand-new request**. There is **no conversation** and **no context**.

---

# Why?

Because every call to `generate_content()` is completely independent. The model receives only the current prompt.

---

# Limitation of Single Prompts

```
Prompt 1 ➔ Response
Prompt 2 ➔ Response
Prompt 3 ➔ Response
```
No relationship exists between prompts.

---

# Building a Real Chat

Real conversations require:
- Memory (through prompt history)
- Context
- Multiple turns

For this, Gemini provides a **Chat API**.

---

# Creating a Chat Session

```python
from google import genai

client = genai.Client(
    api_key="YOUR_API_KEY"
)

chat = client.chats.create(
    model="gemini-2.5-flash"
)
```

---

# What Happened Here?

This line creates a new conversation. Think of it as opening a new chat window. The `chat` object now becomes responsible for:
- Maintaining conversation history
- Sending user messages
- Receiving assistant replies
- Preserving context

---

# First Conversation

```python
response = chat.send_message(
    "I have 2 dogs in my house."
)

print(response.text)
```

---

# Possible Output

```text
That's wonderful! Dogs make excellent companions. What breed are they?
```

---

# Second Conversation

Now send another message.

```python
response = chat.send_message(
    "How many paws are in my house?"
)

print(response.text)
```

---

# Output

```text
If you have two dogs, and each dog has four paws, there are 8 paws in your house.
```

---

# Why Did It Work?

Notice something interesting. We never repeated "I have 2 dogs." Yet the model correctly answered "8 paws". It appears as though Gemini remembered.

But remember: the model doesn't have memory. The SDK simply resent the previous conversation.

---

# Complete Example

```python
from google import genai

# Initialize client
client = genai.Client(
    api_key="YOUR_API_KEY"
)

# Create a chat session
chat = client.chats.create(
    model="gemini-2.5-flash"
)

# First message
response = chat.send_message(
    "I have 2 dogs in my house."
)

print(response.text)

# Second message
response = chat.send_message(
    "How many paws are in my house?"
)

print(response.text)

# Display conversation history
print("\nConversation History:\n")

for message in chat.get_history():
    print(
        f"{message.role.capitalize()}: {message.parts[0].text}"
    )
```

---

# Sample Output

```text
Model: That's wonderful!
User: I have 2 dogs in my house.
Model: Dogs are amazing companions!
User: How many paws are in my house?
Model: Two dogs have eight paws.
```

---

# Step-by-Step Code Explanation

Let's understand each line in detail.

### Step 1
```python
from google import genai
```
This imports Google's official Gemini SDK. Without this module, Python cannot communicate with Gemini.

### Step 2
```python
client = genai.Client(
    api_key="YOUR_API_KEY"
)
```
Creates the Gemini client. The API key authenticates you, identifies your project, and allows access to Gemini models. Think of it like logging into Google's AI service.

### Step 3
```python
chat = client.chats.create(
    model="gemini-2.5-flash"
)
```
This starts a brand-new conversation. The returned `chat` object manages conversation history, message ordering, assistant replies, and context preservation. Think of it like opening WhatsApp and starting a new chat.

### Step 4
```python
chat.send_message(
    "I have 2 dogs."
)
```
The SDK automatically creates:
```json
{
    "role": "user",
    "content": "I have 2 dogs."
}
```
You never have to create the JSON manually.

### Step 5
```python
print(response.text)
```
Displays the assistant's reply. Example: "That's wonderful!"

### Step 6
```python
chat.send_message(
    "How many paws are in my house?"
)
```
This is where Chat Completion becomes powerful. The SDK sends:
```text
User: I have 2 dogs.
Assistant: That's wonderful.
User: How many paws are in my house?
```
The assistant now has sufficient context.

### Step 7
```python
for message in chat.get_history():
```
This retrieves the complete conversation history maintained by the SDK. It helps developers debug conversations, save chat history, display previous messages, and continue conversations later.

---

# Visualizing the Conversation

```
User: I have 2 dogs. ➔ Assistant: Dogs are wonderful. ➔ User: How many paws? ➔ Assistant: 8 paws.
```
Every turn is automatically stored.

---

# What Happens Internally?

The SDK maintains something similar to:
```json
[
    {
        "role": "user",
        "content": "I have 2 dogs."
    },
    {
        "role": "assistant",
        "content": "Dogs are wonderful."
    },
    {
        "role": "user",
        "content": "How many paws?"
    }
]
```
Whenever you call `chat.send_message()`, the SDK sends the **entire conversation history** to Gemini.

---

# Architecture

```text
User ➔ Chat SDK ➔ Store History ➔ Create Message List ➔ Gemini API ➔ LLM ➔ Assistant Response ➔ Append History ➔ Display Output
```

---

# Why Does the Model Appear to Remember?

It doesn't. Instead, every request contains previous user messages and previous assistant messages. The model simply reads them again.

---

# Important Insight

The following methods behave differently:

## Without Chat
```python
generate_content()
```
Every request is independent.

## With Chat
```python
chat.send_message()
```
Every request contains conversation history.

---

# Comparison

| Feature | generate_content() | chat.send_message() |
|---|---|---|
| Single Prompt | ✅ | ❌ |
| Multi-turn Chat | ❌ | ✅ |
| Context Awareness | ❌ | ✅ |
| Conversation History | ❌ | ✅ |
| Suitable for Chatbots | ❌ | ✅ |

---

# Interview Questions

### 1. What is the difference between `generate_content()` and `chat.send_message()`?
`generate_content()` handles independent prompts, while `chat.send_message()` maintains conversation history for multi-turn interactions.

### 2. Does Gemini remember previous messages?
No. The SDK stores conversation history and sends it with every request.

### 3. What does `chat.get_history()` return?
It returns all previous user and assistant messages in the current chat session.

### 4. Why is the Chat API preferred for chatbots?
Because it automatically manages conversation history and context.

### 5. What happens if a new chat session is created?
A completely new conversation begins. Previous history is not automatically included.

---

# Best Practices
- ✔ Use `generate_content()` for one-time tasks.
- ✔ Use `chat.send_message()` for conversational applications.
- ✔ Store conversation history in your database if conversations must continue across sessions.
- ✔ Monitor token usage as conversations grow.
- ✔ Apply summarization or truncation for long chats.

---

# Key Takeaways
- `generate_content()` is suitable for single-turn interactions.
- `chat.send_message()` enables multi-turn conversations.
- The Gemini SDK automatically maintains conversation history.
- Every new message includes previous conversation context.
- The model appears to remember because previous messages are resent with each request.
- Developers can inspect the conversation using `chat.get_history()`.
- Multi-turn conversations are implemented through **prompt engineering**, not actual memory.

---

# What's Next?

In **Part 9**, we'll explore one of the most important concepts in LLMs:
## Context Window
You'll learn:
- What is a Context Window?
- Why every model has a token limit
- What happens when the limit is exceeded
- Why models appear to "forget" older messages
- How context windows affect real-world AI applications
