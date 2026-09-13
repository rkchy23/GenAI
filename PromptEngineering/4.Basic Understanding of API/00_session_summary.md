# Session 4: Basic Understanding of APIs (Master Guide)

Welcome to the restructured and reformatted guide for **Session 4: Basic Understanding of APIs**.

To facilitate learning, revision, and reference, this session has been split into **5 structured submodules**. Each submodule has been formatted as clean, standard Markdown.

---

## Session Objectives

By the end of this session, you will be able to:
- Understand how requests are routed and connections are established across the web.
- Explain the role of clients and servers in web architectures.
- Define what an API is and describe its purpose.
- Differentiate between dedicated serverful architectures and event-driven serverless platforms.
- Understand the HTTP protocol, construct structured JSON payloads, and utilize HTTP methods and status codes.

---

## Submodule Navigation Index

### 📂 [Module 1: How the Web Works: The Lifecycle of a Web Request](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/01_how_the_web_works.md)
*   **Concepts covered:** DNS resolution; TCP three-way handshake (SYN, SYN-ACK, ACK); **TLS/SSL & mTLS cryptographic handshakes**; encrypted data packets (header vs. payload); IP vs. MAC addresses; sequence diagram; and **Transport Security (TLS/mTLS) vs. Application Security (JWS/JWE)**.
*   **Key focus:** The complete 6-step lifecycle of an encrypted HTTPS web request from DNS lookup to connection termination.

### 📂 [Module 2: Client-Server Architecture & API Fundamentals](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/02_client_server_architecture_and_api_fundamentals.md)
*   **Concepts covered:** The request-response cycle; role separation between local devices and remote servers; the restaurant dining analogy; and APIs as abstraction layers.
*   **Key focus:** Communicating with remote servers without having to understand their internal algorithms.

### 📂 [Module 3: Backend Architectures: Serverful vs. Serverless APIs](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/03_serverful_vs_serverless_apis.md)
*   **Concepts covered:** Dedicated VMs (FastAPI/Llama deploys) vs. on-demand event-driven containers (Gemini API calls); billing models (hourly vs. active milliseconds/tokens); and scalability behaviors.
*   **Key focus:** Analyzing trade-offs like cold starts, infrastructure overhead, and cost optimization.

### 📂 [Module 4: HTTP Protocol, JSON, & Visualizing Real APIs](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/04_http_protocol_json_and_visualizing_real_apis.md)
*   **Concepts covered:** Data exchange language; key-value JSON parsing; standardizing communications via HTTP; and the medical clipboard form analogy.
*   **Hands-on:** Direct query to a live endpoint (`jsonplaceholder.typicode.com/users/1`) to inspect a real JSON payload.

### 📂 [Module 5: HTTP Methods & Status Codes](file:///C:/Rajesh/Aprompt%20Engineering/PromptEngineering/4.Basic%20Understanding%20of%20API/05_http_methods_and_status_codes.md)
*   **Concepts covered:** Action verbs (GET, POST, PUT, PATCH, DELETE); why LLM models require POST requests; and reading HTTP status code classes (1xx, 2xx, 3xx, 4xx, 5xx) to debug API errors.
*   **Key focus:** Troubleshooting common issues like 401 (auth keys) and 429 (rate limits).
