# Module 3: Multiple Function Calling (Sequential Workflows)

## Objective
By the end of this module, you will be able to:
- Explain why complex queries require multiple function calls.
- Design and execute **Sequential Function Calling** pipelines.
- Trace how data flows from the output of one tool into the input arguments of another.

---

## The Challenge of Multi-Step Queries

Many user queries cannot be solved with a single API call. For example, if a user asks:
> *"Plan a weekend trip from Delhi to Manali, including weather updates and hotel recommendations."*

Solving this query requires querying three separate systems:
1. **Weather API:** To check the forecast.
2. **Hotel API:** To find available lodgings.
3. **Maps API:** To calculate travel duration and directions.

The LLM must coordinate these calls, waiting for intermediate responses before compiling the final plan.

---

## What is Multiple Function Calling?

**Multiple Function Calling** is the process where an LLM:
- Detects that a user query requires data from multiple registered tools.
- Emits multiple structured function calls.
- Coordinates tool execution either **sequentially** (dependent calls) or **in parallel** (independent calls).
- Combines the outputs from all tools into a single, comprehensive response.

---

## Sequential Function Calling (Dependent Workflows)

In a **Sequential** workflow, one tool call depends directly on the output of another. The second tool cannot be called until the first tool has finished and returned its data.

```plaintext
[User Query] ➔ [Call Tool A] ➔ [Result A] ➔ [Inject Result A into Tool B] ➔ [Result B] ➔ [Final Response]
```

### Step-by-Step Case Study: Tesla Stock Conversion
- **Query:** *"What is Tesla's current stock price in EUR?"*

#### Step 1: Tool Selection
The LLM evaluates the query and realizes it needs two distinct tools:
1. `get_stock_price(ticker)`: To retrieve the price (returned in USD).
2. `convert_currency(amount, from_currency, to_currency)`: To convert the currency.

#### Step 2: Executing the First Call (Stock Retrieval)
The LLM emits the first call to retrieve the USD stock price:

```json
{
  "name": "get_stock_price",
  "arguments": {
    "ticker": "TSLA"
  }
}
```

The developer's backend executes this function against a financial API, returning:

```json
{
  "ticker": "TSLA",
  "price": 252.34,
  "currency": "USD"
}
```

#### Step 3: Executing the Second Call (Currency Conversion)
The developer feeds the stock price result back to the LLM. The LLM reads the price ($252.34) and uses it to construct the input arguments for the second tool:

```json
{
  "name": "convert_currency",
  "arguments": {
    "amount": 252.34,
    "from_currency": "USD",
    "to_currency": "EUR"
  }
}
```

The backend executes the currency conversion API, returning:

```json
{
  "from_currency": "USD",
  "to_currency": "EUR",
  "converted_amount": 230.10
}
```

#### Step 4: Final Synthesis
The backend feeds the conversion result back to the LLM. The model combines both data points into a conversational response:
- **Final Answer:** *"Tesla's stock is currently trading at $252.34 USD, which is approximately €230.10 EUR."*
