# Session 5: API Integration with LLMs
## Module 2: Authentication, API Keys & Security

### Objective
By the end of this module, you will be able to:
- Explain the role of authentication and API keys in programmatic systems.
- Create and retrieve an API key using Google AI Studio.
- Implement security best practices to protect keys from leaks, misuse, and theft.

---

### What is an API Key?

An **API Key** is a unique, confidential string of characters that acts as a secure identity card for your application. When your script sends a query to an LLM provider, it must present this key to verify its identity.

#### Office Building Analogy
Imagine you are visiting a highly secure corporate office. 
*   To get past the lobby, you must scan a physical access badge.
*   The guards do not check your verbal claims—they require the badge.
*   If your badge is scanned and validated, the turnstile opens, and your building permissions are loaded.

An API key works the same way:
- **Identity Verification:** Tells the server exactly which user account is calling the model.
- **Access Control:** Determines which models (e.g. Flash vs. Pro) you are permitted to use.
- **Billing & Tracking:** Measures how many tokens you consume so the provider can bill you or apply rate limits.

---

### Step-by-Step: Generating a Google Gemini API Key

To call Google's Gemini models programmatically, you need a key from Google AI Studio.

1.  **Visit AI Studio:** Go to the official Google AI Studio developer console (ensure you are logged into your Google/Workspace account).
2.  **Navigate to Keys:** Click on the **"Get API key"** button, located in the top-left navigation panel.
3.  **Create Key:** Click **"Create API Key"**.
4.  **Select Project:** Select a Google Cloud Project (or create a new default project).
5.  **Retrieve Key:** Click **"Create API Key in existing project"**. Copy the generated key string and save it securely.

---

### Secure API Key Management

Because API keys represent direct access to compute resources and billing accounts, leaking a key can lead to massive financial bills or unauthorized data access. 

#### 1. Never Hardcode Keys in Source Code
Hardcoding keys makes them visible to anyone who accesses your repository, and automated scanners search public platforms (like GitHub) for leaked keys.

```python
# ❌ DANGEROUS: DO NOT DO THIS!
API_KEY = "AIzaSy..." 
```

#### 2. Use Environment Variables and `.env` Files
Store your keys locally in a separate configuration file and load them dynamically into your environment.

**Step A:** Create a file named `.env` in your project folder:
```env
# .env
GOOGLE_API_KEY=AIzaSyYourSecretKeyHere
```

**Step B:** Install `python-dotenv`:
```bash
pip install python-dotenv
```

**Step C:** Load the variable in Python:
```python
import os
from dotenv import load_dotenv

# Load key into OS environment
load_dotenv()

# Retrieve key securely
api_key = os.getenv("GOOGLE_API_KEY")
```

#### 3. Exclude Secrets Using `.gitignore`
Ensure Git ignores your `.env` file so it is never committed or pushed to remote repositories. Add the following line to your `.gitignore` file:
```text
.env
```

#### 4. Apply Scoping & Role-Based Permissions
If your API provider supports key scoping:
- Create separate keys for Development, Staging, and Production environments.
- Use read-only or restricted-tier keys for testing phases.
- Grant each key the minimum required privileges (Principle of Least Privilege).

#### 5. Implement Request Constraints
Configure security settings in your cloud console:
- **IP Address Whitelisting:** Restrict key usage to requests originating from your application's server IP.
- **Usage Caps & Quotas:** Set daily or hourly budget limits to stop automated loops from draining funds if a key is compromised.
- **Key Expiry:** Set expiration dates for testing keys.
