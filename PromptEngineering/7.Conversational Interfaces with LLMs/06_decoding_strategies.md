# Session 7: Conversational Interfaces with LLMs

# Part 5: Decoding Strategies in Large Language Models

---

# Introduction

In Part 4, we learned that after understanding the context, an LLM predicts the probability of every possible next token.

For example:
Current sentence:
```text
The cat sat on the
```

The model predicts:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |
| elephant | 0.0001 |

At this stage, the model **knows the probability of every possible next token**, but it still has one important decision to make:
> **Which token should actually be generated?**

This decision is made using **Decoding Strategies**.

---

# What is a Decoding Strategy?

A **Decoding Strategy** is the algorithm used by a language model to choose the next token from all possible predicted tokens. Although the model knows the probabilities, it does not always choose the highest one. Different decoding strategies produce different behaviors. Some generate:
- Accurate responses
- Creative stories
- Diverse conversations
- Deterministic answers

---

# Why Are Decoding Strategies Important?

Consider the following probabilities:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| chair | 0.04 |
| banana | 0.01 |

Different decoding strategies will choose different tokens from this same probability distribution. That is why asking ChatGPT the same question multiple times can sometimes produce different responses.

---

# Common Decoding Strategies

The most widely used decoding methods are:
1. Greedy Decoding
2. Random Sampling
3. Top-$k$ Sampling
4. Top-$p$ (Nucleus Sampling)

Let's understand each one in detail.

---

# 5.1 Greedy Decoding

## Definition
Greedy Decoding always selects the token with the **highest probability**. It never considers any other option.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |

Greedy Decoding chooses `mat` because it has the highest probability.

---

## Visual Representation
```
Possible Tokens (mat 65%, sofa 20%, floor 10%, banana 1%) ➔ Choose Highest ➔ mat
```

---

## Characteristics
- Always deterministic
- Same input produces the same output
- Very fast
- No randomness

---

## Advantages
- Fast
- Predictable
- Stable output
- Excellent for factual tasks

Examples:
- Mathematics
- Code generation
- SQL queries
- Technical documentation

---

## Disadvantages
- Less creative
- Repetitive
- Can generate boring responses
- Doesn't explore alternative possibilities

---

## Real-World Example
Question:
```
What is 2 + 2?
```
Greedy Decoding:
```
4
```
There is only one correct answer. No creativity is needed.

---

# 5.2 Random Sampling

## Definition
Instead of always selecting the highest probability token, Random Sampling chooses a token randomly, but higher probability tokens have a greater chance of being selected.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| banana | 0.01 |

Possible outputs: `mat` or `sofa` or `floor`. Although "mat" is the most likely, there is still a chance that another token may be selected.

---

## Visual Representation
```
Possible Tokens (mat 65%, sofa 20%, floor 10%, banana 1%) ➔ Random Choice ➔ mat / sofa / floor
```

---

## Characteristics
- Introduces randomness
- Responses vary
- More natural
- Less predictable

---

## Advantages
- Creative responses
- More diverse conversations
- Less repetition
- Better storytelling

---

## Disadvantages
- Can produce inconsistent answers
- Occasionally generates incorrect or nonsensical responses
- Not suitable for precision-critical applications

---

## Real-World Example
Prompt:
```
Write a fantasy story.
```
Random Sampling may produce a completely different story every time.

---

# 5.3 Top-$k$ Sampling

## Definition
Top-$k$ Sampling limits the selection to only the **top $k$ highest probability tokens**. The final token is randomly selected from this smaller group.

---

## Example
Suppose $k = 3$.

Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.10 |
| chair | 0.04 |
| banana | 0.01 |

The model ignores `chair` and `banana` and only keeps:
```
mat
sofa
floor
```
Then it randomly selects one of these three.

---

## Visual Representation
```
Original Tokens ➔ Top 3 (mat, sofa, floor) ➔ Random Selection
```

---

## Advantages
- Balances creativity and accuracy
- Eliminates extremely unlikely tokens
- Generates more meaningful responses

---

## Disadvantages
- Choosing the value of $k$ is difficult
- Rare but relevant tokens may be ignored
- Fixed size doesn't adapt to different situations

---

## Real-World Example
Prompt:
```
Suggest a restaurant.
```
Instead of considering every restaurant, the model first selects the three best options, then randomly chooses one.

---

# 5.4 Top-$p$ Sampling (Nucleus Sampling)

## Definition
Instead of selecting a fixed number of tokens, Top-$p$ Sampling selects the **smallest set of tokens whose cumulative probability exceeds a threshold $p$**.

For example, $p = 0.90$. The model keeps adding tokens until the cumulative probability reaches 90%.

---

## Example
Probability distribution:
| Token | Probability |
|---|---:|
| mat | 0.65 |
| sofa | 0.20 |
| floor | 0.08 |
| chair | 0.04 |
| banana | 0.02 |
| elephant | 0.01 |

Cumulative probabilities:
| Token | Cumulative |
|---|---:|
| mat | 0.65 |
| sofa | 0.85 |
| floor | 0.93 |

If $p = 0.90$, the selected pool becomes:
```
mat
sofa
floor
```
Only these tokens participate in the random selection.

---

## Visual Representation
```
Probability Distribution ➔ Keep Until 90% (mat, sofa, floor) ➔ Random Selection
```

---

## Why Is It Better Than Top-$k$?
Top-$k$ always keeps a fixed number of tokens. Example: Top-5 always keeps five tokens, even when the model is already very confident.

Top-$p$ adapts dynamically. If the model is very confident, it keeps fewer tokens. If the model is uncertain, it keeps more tokens.

---

## Advantages
- Dynamic selection
- More natural responses
- Better balance between creativity and accuracy
- Preferred by modern LLMs

---

## Disadvantages
- Slightly more complex
- Output changes between runs
- Requires tuning of $p$

---

# Comparison of Decoding Strategies

| Strategy | Creativity | Accuracy | Deterministic | Use Cases |
|---|---|---|---|---|
| Greedy | Low | Very High | Yes | Math, Code, SQL |
| Random Sampling | Very High | Low | No | Stories, Brainstorming |
| Top-$k$ | Medium | High | No | General Chatbots |
| Top-$p$ | High | High | No | Modern AI Assistants |

---

# Which Strategy Do Modern LLMs Use?

Large Language Models such as ChatGPT, Gemini, Claude, and Llama generally use combinations of Temperature, Top-$p$ Sampling, and sometimes Top-$k$ Sampling.

Pure Greedy Decoding is rarely used for conversational AI because it often produces repetitive responses.

---

# Real-World Examples

## Mathematics
Question:
```text
What is 125 × 24?
```
Best strategy: Greedy Decoding
Reason: Only one correct answer exists.

---

## Story Generation
Prompt:
```text
Write a horror story.
```
Best strategy: Random Sampling
Reason: Creativity is more important than precision.

---

## Customer Support
Prompt:
```text
My payment failed.
```
Best strategy: Top-$p$ Sampling
Reason: Responses should be accurate while still sounding natural.

---

## Coding Assistant
Prompt:
```text
Write a FastAPI CRUD API.
```
Best strategy: Greedy or Low-Temperature Top-$p$
Reason: Code should be deterministic and correct.

---

# Interview Questions

### 1. What is a decoding strategy?
A decoding strategy determines how an LLM selects the next token after computing probabilities.

### 2. What is Greedy Decoding?
It always selects the token with the highest probability.

### 3. What is Random Sampling?
It randomly selects the next token based on probability distribution. Higher probability tokens are more likely to be chosen.

### 4. What is Top-$k$ Sampling?
It limits token selection to the top $k$ highest-probability tokens before randomly choosing one.

### 5. What is Top-$p$ Sampling?
It selects the smallest set of tokens whose cumulative probability exceeds $p$, then randomly samples from that set.

### 6. Which decoding strategy is commonly used by ChatGPT?
Modern LLMs typically use **Top-$p$ Sampling** (often combined with **Temperature**) because it balances creativity and coherence.

---

# Key Takeaways
- After predicting token probabilities, an LLM must choose one token to generate.
- This selection process is controlled by a **Decoding Strategy**.
- **Greedy Decoding** always selects the highest-probability token.
- **Random Sampling** introduces randomness for creative outputs.
- **Top-$k$ Sampling** restricts selection to the top $k$ tokens.
- **Top-$p$ (Nucleus Sampling)** dynamically selects tokens based on cumulative probability.
- Modern conversational AI systems primarily rely on **Top-$p$ Sampling** because it produces more natural, varied, and human-like responses.

---

# What's Next?

In **Part 6**, we'll explore what happens behind the scenes when you send a message to ChatGPT or Gemini. We'll learn:
- How messages are wrapped into structured objects
- How conversation history is flattened into a prompt
- Tokenization and token generation
- Why ChatGPT appears to remember previous messages
- Why LLMs do **not** actually have memory
