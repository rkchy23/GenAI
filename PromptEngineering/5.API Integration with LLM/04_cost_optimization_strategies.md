# Session 5: API Integration with LLMs
## Module 4: Cost Optimization Strategies

### Objective
By the end of this module, you will be able to:
- Apply prompt engineering techniques to reduce input token counts.
- Design a tiered model routing system to leverage cheaper models.
- Implement API response caching and output size limits to control token budgets.

---

### Cost Optimization in Production

In a small sandbox environment, token usage is cheap. But in a production application serving thousands of active users, small inefficiencies compound rapidly. 

To run an LLM application at scale, developers must treat prompt engineering not just as a tool for accuracy, but also as a tool for **cost engineering**.

---

### Five Core Optimization Techniques

#### 1. Use Shorter, More Precise Prompts
Every instruction, system rule, and variable counts as an input token. Removing conversational boilerplate and using direct instructions decreases input tokens without affecting response quality.

*   **Vague Prompt (65 tokens):**
    > *"You are a smart AI assistant working in a customer support environment. Your task is to read the following user message carefully and decide whether their tone is Positive, Neutral, or Very Negative. Please respond with only one of the three options: Positive, Neutral, or Very Negative. Message: 'I’ve been waiting for an order update for 5 days now. This is frustrating.'"*
*   **Optimized Prompt (20 tokens):**
    > *"Classify the sentiment as: Positive, Neutral, or Very Negative. Message: 'I’ve been waiting for an order update for 5 days now. This is frustrating.'"*

##### Cost Impact (At $100,000$ requests/month):
- **Vague Prompt:** $100,000 \times 65 \text{ tokens} = 6.5 \text{ million tokens} \approx \$9.75$
- **Optimized Prompt:** $100,000 \times 20 \text{ tokens} = 2 \text{ million tokens} \approx \$3.00$
- **Savings:** **69% cost reduction** for a single classification step.

---

#### 2. Tiered Model Routing (Match Task to Complexity)
High-end reasoning models (like Gemini 2.5 Pro) are significantly more expensive than lightweight models (like Gemini 2.5 Flash). You can reduce costs by routing simple queries to lightweight models, reserving expensive models for complex reasoning.

##### Case Study: Sentiment-Based Routing
Suppose you receive $10,000$ customer queries per day.
- **Without Optimization:** You route all queries to an expensive model costing $\$0.90$ per call.
  - *Daily Cost:* $10,000 \times \$0.90 = \$9,000/\text{day}$ ($\$270,000/\text{month}$)
- **With Optimization:** You run a quick classification step and route queries by complexity:
  - *Positive Queries (30%):* Sent to a static FAQ lookup or lightweight tier ($\$0.20$ per call).
  - *Neutral Queries (50%):* Sent to a standard chatbot API ($\$0.40$ per call).
  - *Negative/Escalation Queries (20%):* Sent to the expensive model ($\$0.90$ per call).

##### Tiered Routing Cost Calculation:

| Category | Volume | Cost per Call | Daily Cost |
| :--- | :--- | :--- | :--- |
| **Negative (Heavy Model)** | 2,000 | \$0.90 | \$1,800 |
| **Neutral (Medium Model)** | 5,000 | \$0.40 | \$2,000 |
| **Positive (FAQ / Static)** | 3,000 | \$0.20 | \$600 |
| **Total** | **10,000** | — | **\$4,400** |

*   **Daily Cost:** $\$4,400/\text{day}$ ($\$132,000/\text{month}$).
*   **Monthly Savings:** **$\$138,000$ (51% cost reduction)**.

---

#### 3. Reuse Responses (Caching)
If users ask the same questions or execute identical tasks repeatedly, you can intercept the query before it hits the LLM API by storing and retrieving past responses from a local database or key-value store (like Redis).

##### Caching Math ($10,000$ queries/day at $\$0.50$ per call with a $20\%$ cache hit rate):
- **Without Caching:** $10,000 \times \$0.50 = \$5,000/\text{day}$ ($\$150,000/\text{month}$).
- **With Caching (20% hit rate):** 2,000 queries are answered instantly for free; 8,000 queries hit the LLM.
  - *New Daily Cost:* $8,000 \times \$0.50 = \$4,000/\text{day}$ ($\$120,000/\text{month}$).
  - *Savings:* **$\$30,000/\text{month}$** and near-zero latency for 20% of users.

---

#### 4. Limit Output Size (`max_tokens`)
LLMs generate text until they hit a stop sequence. If a model hallucinates or writes a verbose essay when a short answer was expected, you pay for those extra output tokens. Always define a `max_tokens` constraint in your API parameters to cap generation length (e.g. `max_tokens=150` for concise summaries).

---

#### 5. Avoid Unnecessary Triggering
Do not trigger API calls on every user keystroke or action. Implement debouncing or configure triggers so that the API is only queried when a user clicks "Submit" or presses "Enter".
