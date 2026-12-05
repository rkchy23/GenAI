# Module 1: Introduction to Tools & Tool Definitions

## Objective
By the end of this module, you will be able to:
- Explain why function calling is essential to bypass Large Language Model (LLM) limitations like the **Knowledge Cutoff**.
- Categorize tools into three types: **Data Retrieval**, **Computation**, and **Action** tools.
- Design a structured **Tool Card** definition containing a Name, Description, Input Schema, and Output Structure.
- Differentiate between a tool's JSON schema interface and its actual Python implementation.

---

## The Knowledge Cutoff Bottleneck

Large Language Models (LLMs) are trained on massive historical text corpora up to a specific date (e.g., January 2025 for Gemini models). Consequently, the model has a **Knowledge Cutoff**:
- It does not know about real-world events, stock movements, or weather conditions that occurred after its training cutoff date.
- If you ask a raw model, *"What is the current price of Tesla stock?"* or *"Who won the game yesterday?"*, it cannot access this information and may hallucinate an outdated or incorrect answer.

To make LLMs useful in dynamic, real-world software, we must give them **Tools** (interfaces to external APIs, databases, and compute runtimes).

```plaintext
[Plain LLM]:   Locked Room ➔ Pre-trained weights ➔ Outdated Knowledge
[Tool-Enabled]: Visual Eyes ➔ API Integrations   ➔ Real-time Execution
```

Tools act as the model's **hands and eyes**, letting it fetch live data, run computations, and execute real-world operations rather than just predicting text.

---

## Three Core Types of Tools

### 1. Data Retrieval Tools (Giving AI "Eyes")
Tools that pull real-time or external database records into the prompt context.
- **Use Cases:** Fetching today's stock price, reading news headlines, or querying customer records.
- **Examples:** Google Search API, database queries.

### 2. Computation Tools (Giving AI a "Calculator")
Tools that perform deterministic mathematical calculations or run code. Since LLMs are token predictors, they frequently make errors on large-digit arithmetic.
- **Use Cases:** Currency conversions, mortgage interest calculations, or code execution.
- **Examples:** Python REPL (Read-Eval-Print Loop), Math APIs.

### 3. Action Tools (Giving AI "Hands")
Tools that allow the LLM to commit state changes in external applications.
- **Use Cases:** Scheduling meetings, sending notifications, or booking flights.
- **Examples:** Google Calendar API, Slack webhooks, SendGrid API.

---

## Anatomy of a Tool Definition (The Tool Card)

A tool is composed of two parts:
1. **The Tool Card (UI Schema):** A JSON description that tells the LLM what the tool is, when to use it, and what parameters it requires.
2. **The Implementation (Engine):** The actual backend code (e.g., a Python function) that runs when the model requests it.

```plaintext
                      ┌───────────────────────────────────────┐
                      │              USER QUERY               │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │                  LLM                  │
                      │   Reads Tool Cards, Matches Intent,   │
                      │      Outputs Structured JSON Call     │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │            DEVELOPER BACKEND          │
                      │  Parses JSON Call, Executes Python,   │
                      │       Returns API Structured Data     │
                      └──────────────────┬────────────────────┘
                                         ▼
                      ┌───────────────────────────────────────┐
                      │                  LLM                  │
                      │    Synthesizes Final Answer for User   │
                      └───────────────────────────────────────┘
```

### Core Components of a Tool Definition:
1. **Name:** A unique, `camelCase` or `snake_case` string identifying the function (e.g., `get_weather_info`).
2. **Description:** A detailed text block explaining what the tool does and when the LLM should invoke it.
3. **Parameters Schema:** A JSON Schema defining input argument names, data types, descriptions, and whether they are required or optional.
4. **Output Structure (Recommended):** The schema of the data returned to the model after execution.

---

## Case Study: Weather Tool Card Schema

Here is the Tool Card specification for a weather-fetching tool:

```json
{
  "name": "get_weather_info",
  "description": "Fetches current or forecast weather for a given city and optional date. Use when the user asks about temperature, rain, forecasts, or carrying an umbrella.",
  "parameters": {
    "type": "object",
    "properties": {
      "city": {
        "type": "string",
        "description": "Name of the city (e.g., Gurugram, Delhi)"
      },
      "date": {
        "type": "string",
        "description": "Date in YYYY-MM-DD format (optional; defaults to today)"
      }
    },
    "required": ["city"]
  }
}
```

---

## Implementing the Backend Function

The Tool Card only tells the model how to request a call. We must write the actual Python logic to execute it. Here is an implementation using the OpenWeatherMap API:

```python
import requests
from datetime import datetime

OPENWEATHER_API_KEY = "YOUR_API_KEY"

def get_weather_info(city: str, date: str = None) -> dict:
    """
    Fetch current or forecast weather for a given city and optional date.
    
    Parameters:
        city (str): Name of the city (e.g., 'Gurugram')
        date (str, optional): Date in YYYY-MM-DD format. Defaults to today.
        
    Returns:
        dict: Weather details (temperature, conditions, humidity)
    """
    # If no date is provided or it matches today, fetch current weather
    if not date or date == datetime.today().strftime('%Y-%m-%d'):
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
    else:
        # Fetch weather forecast
        url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={OPENWEATHER_API_KEY}&units=metric"
        
    response = requests.get(url)
    data = response.json()
    
    if response.status_code == 200:
        if "weather" in data:  # Current weather response
            return {
                "temperature": f"{data['main']['temp']} °C",
                "condition": data['weather'][0]['description'],
                "humidity": f"{data['main']['humidity']}%",
                "source": "OpenWeatherAPI"
            }
        else:  # Forecast response parsing
            return {
                "message": "Forecast details available; refine filter for specific dates.",
                "source": "OpenWeatherAPI"
            }
    else:
        raise Exception(f"API Error: {data.get('message', 'Unknown failure')}")
```
