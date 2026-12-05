# Module 5: HTTP Methods & Status Codes

## Objective
By the end of this module, you will be able to:
* Identify and implement the five core **HTTP Methods** (GET, POST, PUT, PATCH, DELETE).
* Explain why LLM APIs primarily use the **POST** method.
* Interpret the five classes of **HTTP Status Codes** to troubleshoot API request failures.

---

## HTTP Methods (The Verbs of Web APIs)

When a client sends a request to a server, it must specify what action it wants to perform. This action is defined by the **HTTP Method**. Think of these methods as verbs that describe operations on server data resources.

```plaintext
GET    ➔ "Give me data"
POST   ➔ "Process or create new data"
PUT    ➔ "Replace existing data completely"
PATCH  ➔ "Modify existing data partially"
DELETE ➔ "Remove data"
```

1. **GET (Retrieve Data):** Used to read information from the server without modifying anything (e.g., fetching a user's profile picture or reading a list of posts).
2. **POST (Submit Data):** Used to send new data to the server for processing or creation.
   * **LLM API Usage:** Nearly all LLM APIs (like Gemini or ChatGPT) use **POST** requests because you are sending a payload (your prompt, temperature parameters, and chat history) to the model server to generate a response.
3. **PUT (Replace Resource):** Used to update an existing resource completely. You must send the entire payload with updates.
4. **PATCH (Partial Update):** Used to modify only specific fields of an existing resource instead of replacing the entire object.
5. **DELETE (Remove Resource):** Tells the server to destroy a specific record or file.

---

## HTTP Status Codes (The Server's Feedback)

Every HTTP response returned by a server contains a three-digit status code. These codes tell you whether a request succeeded, failed, or requires further action.

### The 5 Classes of Status Codes

* **1xx: Informational (Request Received):** Indicates the request was received and is continuing to process.
  * *100 Continue:* The server received the request headers and is waiting for the body payload.
* **2xx: Success (Request Completed):** The request was successfully received, parsed, and executed.
  * *200 OK:* The standard success response containing the requested data.
  * *201 Created:* The request succeeded and a new resource was created (commonly returned by POST requests).
* **3xx: Redirection (Further Action Needed):** The client must redirect its request to a different address.
  * *301 Moved Permanently:* The resource has been moved to a new URL.
  * *302 Found:* The resource is temporarily located at a different URL.
* **4xx: Client Error (Invalid Request):** The request contains an error made by the client (bad syntax, missing keys, auth failures).
  * *400 Bad Request:* The request payload was malformed or missing parameters.
  * *401 Unauthorized:* The client must authenticate (e.g., your API key is missing or invalid).
  * *403 Forbidden:* The client is authenticated but does not have permission to access that specific resource.
  * *404 Not Found:* The server cannot find the requested URL or resource path.
* **5xx: Server Error (Internal Failure):** The client's request was valid, but the server failed to process it due to an internal error or outage.
  * *500 Internal Server Error:* A generic crash or exception occurred on the server side.
  * *503 Service Unavailable:* The server is overloaded or down for maintenance.
