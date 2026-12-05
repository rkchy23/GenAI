# Module 6: Handling Validation Failures Gracefully

### Objective
By the end of this module, you will be able to:
- Explain why validation checks fail in production environments.
- Implement five essential techniques to handle validation failures without crashing your pipeline.

---

### The Reality of Production Failures

In a development sandbox, a validation crash is easy to fix. But in a production setting, one malformed response from the model could cause:
- Application crashes (Internal Server Errors).
- Broken automated processing queues.
- Negative user experiences.

When designing large-scale systems, **perfection is not the goal—robustness is**. You must anticipate that the model will occasionally output invalid data and build fallback logic to handle it gracefully.

---

### Five Techniques to Handle Validation Failures

#### 1. Try-Except Blocks (First Line of Defense)
Always wrap your parser calls in try-except blocks. When Pydantic raises a `ValidationError`, catch it immediately to prevent the script from crashing.

*   **Analogy:** Like validating forms in a web application. If a user inputs an invalid email, you do not crash the website—you handle the exception and prompt the user.

```python
try:
    structured_data = parser.parse(response.content)
except Exception as e:
    # Handle the error gracefully instead of crashing
    print(f"Parsing failed: {e}")
```

#### 2. Logging Invalid Outputs (Auditing)
Do not discard validation failures. Log the exception details and the raw response text in a database or monitoring platform (e.g. Sentry, Datadog).

*   **Why it matters:** These logs help you identify edge cases, refine prompts, and create a dataset of failures for future model fine-tuning.

```python
import logging

try:
    structured_data = parser.parse(response.content)
except Exception as e:
    logging.error(f"Validation failed. Error: {e}")
    logging.debug(f"Raw response was: {response.content}")
```

#### 3. Self-Correcting Retry Prompt (Ask Again, But Better)
If the output fails validation, you can programmatically request the LLM to correct its own mistake. You send a secondary request containing the *original text*, the *invalid response*, and the *error log*, asking the LLM to fix it.

*   **Analogy:** Telling a coworker: *"You sent this report in a spreadsheet instead of PDF; could you please convert it and resend?"*

```python
from langchain.output_parsers import OutputFixingParser

# LangChain provides an OutputFixingParser that wraps your model and parser.
# If parsing fails, it automatically issues a corrective prompt to the LLM.
fixing_parser = OutputFixingParser.from_llm(
    parser=parser, 
    llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
)

# This will automatically retry with a corrective prompt under the hood if it fails
structured_data = fixing_parser.parse(response.content)
```

#### 4. Fallback Responses (Safe Defaults)
If a retry fails, prevent your API from failing by returning a safe default response or default schema instance.

*   **Analogy:** A restaurant sends a complimentary appetizer or drink if your ordered meal is delayed. It keeps the customer happy and engaged.

```python
class ProfileSchema(BaseModel):
    name: str = "Unknown"
    skills: list = []
    experience_years: int = 0

try:
    structured_data = parser.parse(response.content)
except Exception as e:
    # Use a safe fallback profile
    structured_data = ProfileSchema(
        name="Unknown (Extraction Failed)", 
        skills=[], 
        experience_years=0
    )
```

#### 5. Post-Processing and Data Cleanup
If you notice recurring minor errors (e.g., the model wrapping numbers in quotes like `"25"`, or returning a string `"Python, Java"` instead of a list `["Python", "Java"]`), write a Python cleanup script to sanitize the raw text *before* running it through the Pydantic parser.

```python
import json

raw_content = response.content.strip()

# Custom cleanup logic: strip markdown code blocks if the model wrapped the JSON
if raw_content.startswith("```json"):
    raw_content = raw_content[7:]
if raw_content.endswith("```"):
    raw_content = raw_content[:-3]
raw_content = raw_content.strip()

# Now parse clean string
structured_data = parser.parse(raw_content)
```
