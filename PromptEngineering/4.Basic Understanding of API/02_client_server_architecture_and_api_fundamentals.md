# Module 2: Client-Server Architecture & API Fundamentals

## Objective
By the end of this module, you will be able to:
* Explain the concept of **Client-Server Architecture**.
* Define what an **API** (Application Programming Interface) is and explain its role as an abstraction layer.
* Map the restaurant waiter analogy to technical system operations.

---

## What is Client-Server Architecture?

The foundational model for modern web systems is the **Client-Server Architecture**. In this setup, tasks and workloads are split between a service requester (the client) and a service provider (the server).

```plaintext
[Client (Browser/App)]  ➔─── HTTP Request ───➔  [Server (Databases/Compute)]
                       Local Device             Remote Data Center
[Client (Browser/App)]  ◄─── HTTP Response ───◄  [Server (Databases/Compute)]
```

* **The Client:** The device or application that initiates a request to retrieve data or perform an action (e.g., your web browser, a mobile app, or a Python script).
* **The Server:** A high-performance computer or virtual machine hosted in a data center that listens for incoming client requests, runs computations, fetches records from databases, and returns the result.
* **The Network:** The transmission medium (the internet) that routes the requests and responses between them.

---

## What is an API?

**API** stands for **Application Programming Interface**. It is a structured contract and communication bridge that allows two distinct software systems to interact and exchange data.

Instead of writing custom network code for every integration, developers use APIs to query external services (e.g., fetching weather data, processing credit card payments, or generating text responses from an LLM).

---

## The Restaurant Waiter Analogy

To understand how Client-Server architecture and APIs work together, consider the experience of dining at a restaurant:

* **The Client (You):** You sit at a table and look at the menu. You want to order a specific meal.
* **The Server (The Kitchen):** The kitchen contains the ingredients, the ovens, and the chefs. This is where the cooking (computation) happens.
* **The API (The Waiter):** You do not walk into the kitchen to prepare your food. Instead, you give your order to the waiter. The waiter carries your request in a structured format to the kitchen. Once the kitchen prepares the meal, the waiter delivers the food back to your table.

In a software system:
1. Your code (the client) places a request (the order).
2. The API (the waiter) formats the request and delivers it to the remote server (the kitchen).
3. The model or database (the server) runs the computation.
4. The API returns the output data (the food) to your application.

---

## The Power of Abstraction

Using an API provides **abstraction**. As a developer:
* You do not need to understand how the remote server works internally (the "black box").
* You do not need to manage the GPU infrastructure, weights, or database configurations of the provider.
* You only need to understand **what parameters to send in the request** (e.g., model name, temperature, prompt text) and **how to handle the structured data returned** (usually a JSON string).
