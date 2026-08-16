# Session 5: API Integration with LLMs
## Module 5: Production Best Practices: Error Handling, Security & Monitoring

### Objective
By the end of this module, you will be able to:
- Handle API rate limits and build an **exponential backoff** retry algorithm.
- Identify common HTTP status codes returned by LLM servers.
- Secure API keys and user inputs against injection attacks.
- Establish logging and monitoring to track costs, error rates, and latency.

---

### Designing for Production Reliability

Running LLM calls in production introduces challenges beyond prompt optimization. You must ensure your system remains stable when model servers fail, secure when users input malicious prompts, and observable when latency spikes.

---

### 1. Avoiding Unnecessary and Repeated API Calls

When users spam your application, or your code executes in a loop, redundant requests increase costs and latency.
*   **Caching:** Store responses to static or repetitive questions (e.g., *"What is the capital of France?"*) in a cache layer (like Redis or in-memory) to bypass the LLM.
*   **Rate Limiting:** Set limits on how many requests a user can make per minute or hour. This protects your API key from being drained by loops or abusive users and prevents the server from returning `429 Too Many Requests` errors.

---

### 2. Handling API Server Failures and Crashes

LLM APIs can experience outages or latency spikes under heavy load. If the API fails and your code has no error handling, the application will crash.

#### Common HTTP Status Codes
*   **400 Bad Request:** The request payload was invalid or malformed.
*   **401 Unauthorized:** The API key is missing, invalid, or expired.
*   **429 Too Many Requests:** You exceeded your rate limit or token quota.
*   **500/503 Internal Server/Service Unavailable:** The model provider's server is down or overloaded.

#### Retry with Exponential Backoff
Instead of retrying immediately (which can worsen server overload and run up API request counts), wait a progressively longer duration between each successive attempt.

```text
Failed Call ➔ [Wait 1s] ➔ Retry 1 ➔ Fail ➔ [Wait 2s] ➔ Retry 2 ➔ Fail ➔ [Wait 4s] ➔ Retry 3 ➔ Fail ➔ Exit/Error
```

Implementing this delay loop helps requests resolve once temporary server overloads subside.

---

### 3. API and Data Security

#### Input Validation and Sanitization
User inputs must be checked and cleaned before being sent to the LLM. Malicious users can use **prompt injection** to hijack the model's instructions (e.g. telling the model to ignore previous rules and output proprietary data). Reject or strip out scripts, system command structures, and unsupported characters.

#### Secret Key Security
- **Never Hardcode Keys:** Use environment variables and `.env` files locally.
- **Production Secrets Managers:** In staging and production environments, retrieve keys from dedicated secret managers (e.g. AWS Secrets Manager, Google Cloud Secret Manager, or HashiCorp Vault) rather than storing them in plain text configuration files.

#### Privacy and Compliance
If your application processes personally identifiable information (PII) like names, emails, medical history, or credit cards, ensure your pipeline complies with relevant data protection regulations (e.g., GDPR, HIPAA). Configure your LLM provider agreements to prevent them from training their models on your API inputs.

---

### 4. Logging & Monitoring (Observability)

You cannot optimize what you do not measure. Once your application is live, you must track its behavior.

#### Logging (App Memory)
Keep structured logs of individual requests:
- Request timestamp.
- Input prompt length and output text.
- Token count consumed (input vs. output).
- Response status code and error messages.
- User feedback (if collected).

#### Monitoring (App Health)
Visualize overall metrics in a dashboard to track:
- **Total Request Volume:** Daily/hourly query counts.
- **Latency:** Average response time in milliseconds.
- **Error Rates:** Percentage of failed API calls.
- **Token Consumption:** Cumulative billing charges.
