# Module 5: Structured Output Validation with Pydantic

### Objective
By the end of this module, you will be able to:
- Explain why LLMs are unpredictable and describe the risks of invalid schemas in production pipelines.
- Use the **Pydantic** library to define data schemas.
- Implement LangChain's **`PydanticOutputParser`** to extract and validate structured JSON outputs from raw LLM responses.

---

### The Problem: Unpredictable LLM Outputs

Large Language Models are probabilistic and non-deterministic text engines. Even if you explicitly prompt a model with:
> *"Respond ONLY in JSON format with keys: name, age, and email."*

The model might still return:
- Missing keys or misspelled keys (e.g., `e-mail` or `mail` instead of `email`).
- Type mismatches (e.g., `"twenty"` instead of `20` for age).
- Leading/trailing conversational explanations (e.g., *"Sure, here is the JSON you requested..."*).
- Markdown code fences (e.g., \`\`\`json ... \`\`\`).

In a small test script, a malformed output is annoying. In a production pipeline processing 10,000 resumes, a single missing key or wrong data type will raise parsing exceptions, crashing your application or corrupting downstream databases.

To secure data integrity, we must enforce strict structure validation using **Pydantic**.

---

### What is Pydantic?

**Pydantic** is a data validation and settings management library for Python. It uses standard Python type annotations to validate and parse data.

If data is correct, Pydantic parses it into an object instance. If types mismatch but are coercible (e.g., the string `"25"` for an integer field), Pydantic automatically converts them. If data is invalid, it throws a structured `ValidationError`.

#### Simple Pydantic Model Example
```python
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    age: int
    email: EmailStr

# Case 1: Coercible data
data_valid = {"name": "Alice", "age": "25", "email": "alice@example.com"}
user = User(**data_valid)
print(user.age)  # Output: 25 (automatically coerced string to integer)

# Case 2: Invalid data
data_invalid = {"name": "Bob", "age": "twenty", "email": "not-an-email"}
try:
    User(**data_invalid)
except Exception as e:
    print(e)  # Raises validation error for 'age' and 'email'
```

---

### LangChain’s `PydanticOutputParser`

LangChain provides the `PydanticOutputParser` to act as a bridge between unpredictable LLM completions and strict Pydantic schemas. 

#### Under the Hood
1.  **Format Instructions:** The parser compiles a set of instructions instructing the model exactly how to structure its JSON and what keys/types to use based on the Pydantic class definition.
2.  **Prompt Injection:** The developer appends these formatting instructions to the prompt.
3.  **Parsing & Validation:** The parser takes the raw output, strips code fences, parses it to JSON, passes it to Pydantic, and yields a validated Python class object.

---

### Hands-on: Person Information Extraction

Let's extract structured person information from raw text and validate it.

#### Step 1: Install Dependencies
```bash
pip install langchain pydantic langchain-google-genai python-dotenv
```

#### Step 2: Write the Validation Script
Create a file named `parse_person.py`:

```python
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.output_parsers import PydanticOutputParser
from pydantic import BaseModel, EmailStr

# Load API key
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# 1. Define the target schema
class Person(BaseModel):
    name: str
    age: int
    email: EmailStr

# 2. Instantiate the parser with the schema
parser = PydanticOutputParser(pydantic_object=Person)

# 3. Retrieve formatting instructions for the prompt
format_instructions = parser.get_format_instructions()

# 4. Prepare the input text and compile the prompt
input_text = "Hi, my name is Priya Sharma. I'm twenty-five and my email is priya.sharma@example.com."

final_prompt = f"""Extract person information from the following text:

{input_text}

{format_instructions}
"""

# 5. Initialize the Gemini Model (using Pro for better schema compliance)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-pro", 
    google_api_key=api_key
)

# 6. Query the model
print("Querying Gemini...")
response = llm.invoke(final_prompt)

# 7. Parse and validate the response
try:
    structured_data = parser.parse(response.content)
    print("\nSuccessfully Parsed & Validated:")
    print(f"Name: {structured_data.name}")
    print(f"Age: {structured_data.age} (Type: {type(structured_data.age)})")
    print(f"Email: {structured_data.email}")
except Exception as e:
    print("\nValidation Failed:")
    print(e)
```
