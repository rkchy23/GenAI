# Module 3: Backend Architectures: Serverful vs. Serverless APIs

## Objective
By the end of this module, you will be able to:
* Compare the architecture and billing models of **Serverful** and **Serverless** APIs.
* Explain how LLMs are deployed under each model.
* Analyze the trade-offs (latency, cost, infrastructure overhead, scaling) of each hosting model.

---

## API Hosting Models

The backend logic of an API must run on a physical computer. How that computer is provisioned, managed, and billed falls into two primary paradigms: **Serverful** and **Serverless**.

---

## Serverful APIs (Always-On Infrastructure)

In a **Serverful** model, your API code is hosted on a dedicated physical server, Virtual Machine (VM), or container cluster. This server runs continuously (24/7), listening for incoming network requests.

* **Analogy:** A restaurant kitchen that stays fully staffed and open 24 hours a day, even during hours when no customers order food.

### LLM Deployment Example
If you download a model (like Llama 3 or Mistral), write a Python script using Flask or FastAPI to wrap it, deploy it to a dedicated GPU instance on AWS EC2, and configure it to stay online, you are running a **Serverful API**.

### Pros
* **Consistent Latency:** The model is pre-loaded into GPU memory. There are no delay spikes on the first request (no "cold starts").
* **Full Control:** You manage the hardware configuration, fine-tuning scripts, weights, and operating system security.

### Cons
* **High Idle Cost:** You pay for the virtual machine hourly, even when zero users are calling the API.
* **Scaling Complexity:** Handling traffic spikes requires manual configuration of load balancers and autoscaling groups.

---

## Serverless APIs (On-Demand Execution)

In a **Serverless** model, you write the application logic and deploy it to a cloud provider. You do not provision, monitor, or manage any physical servers. The cloud provider automatically spins up container instances to run your code when a request arrives, handles scaling, and tears the containers down when idle.

* **Analogy:** A digital vending machine. It consumes minimal power when idle. When a customer inserts coins and makes a selection, it executes the mechanical drop on-demand, and then goes back to standby mode.

### LLM Deployment Example
When you call the Google Gemini API using their SDK, you are hitting a serverless endpoint. Google’s cloud automatically spins up inference engines, loads weights, processes your prompt, returns the text response, and releases the hardware resources.

### Pros
* **Highly Cost-Efficient:** You are billed only for the execution time (per token/millisecond). There is no idle container charge.
* **Infinite Scalability:** The platform automatically scales from 1 query to 1 million queries without any manual configuration.
* **No Infrastructure Management:** The developer focuses entirely on application code.

### Cons
* **Cold Starts:** If the API has not been invoked recently, there may be a latency delay on the first call while the container spins up and loads dependencies.
* **Vendor Lock-In:** Your logic is tightly integrated with the provider's serverless infrastructure (e.g., AWS Lambda, Google Cloud Functions).

---

## Comparison Summary

| Feature | Serverful APIs | Serverless APIs |
| :--- | :--- | :--- |
| **Server Management** | You manage VMs, OS patches, and scaling. | Provider manages all underlying servers. |
| **Billing Model** | Pay a flat rate per hour/month for the VM. | Pay only for active execution time/tokens. |
| **Autoscaling** | Manual setup; slower to scale to traffic spikes. | Instant and automatic scaling out-of-the-box. |
| **First-Request Latency** | **Low:** Server is always warm. | **Variable:** Subject to "cold start" delays. |
| **Best For** | Heavy models, custom hardware, constant workloads. | Event-driven apps, chatbots, prototype deployments. |
