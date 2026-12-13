<style>
    /* ===================================================
   Modern Markdown Documentation Theme
   Inspired by GitHub + VS Code Dark
=================================================== */

:root{
    --bg:#0d1117;
    --card:#161b22;
    --border:#30363d;

    --text:#e6edf3;
    --muted:#8b949e;

    --blue:#58a6ff;
    --green:#3fb950;
    --yellow:#d29922;
    --red:#f85149;
    --purple:#bc8cff;
    --cyan:#79c0ff;

    --code-bg:#161b22;
    --inline-code:#79c0ff;
}

body{
    background:var(--bg);
    color:var(--text);
    font-family:
        "Segoe UI",
        Roboto,
        Helvetica,
        Arial,
        sans-serif;

    line-height:1.8;
    max-width:1100px;
    margin:auto;
    padding:50px;
}

/* ===========================================
   HEADINGS
=========================================== */

h1{
    color:var(--blue);
    border-bottom:3px solid var(--blue);
    padding-bottom:12px;
    margin-top:60px;
    font-size:42px;
}

h2{
    color:var(--green);
    border-left:6px solid var(--green);
    padding-left:15px;
    margin-top:45px;
    font-size:30px;
}

h3{
    color:var(--yellow);
    margin-top:35px;
    font-size:24px;
}

h4{
    color:var(--purple);
    margin-top:30px;
}

/* ===========================================
   PARAGRAPH
=========================================== */

p{
    font-size:18px;
    color:var(--text);
}

/* ===========================================
   LISTS
=========================================== */

ul{
    margin-left:25px;
}

li{
    margin:10px 0;
}

/* ===========================================
   TABLES
=========================================== */

table{
    width:100%;
    border-collapse:collapse;
    margin:30px 0;
    overflow:hidden;
    border-radius:10px;
}

th{
    background:#1f6feb;
    color:white;
    padding:15px;
    text-align:left;
}

td{
    background:#161b22;
    padding:14px;
    border:1px solid #30363d;
}

tr:nth-child(even) td{
    background:#21262d;
}

/* ===========================================
   BLOCKQUOTE
=========================================== */

blockquote{
    border-left:6px solid var(--blue);
    background:#161b22;
    padding:20px;
    border-radius:8px;
    color:#c9d1d9;
    margin:25px 0;
}

/* ===========================================
   CODE BLOCK
=========================================== */

pre{
    background:var(--code-bg);
    border-radius:10px;
    border:1px solid var(--border);
    padding:20px;
    overflow:auto;
    font-size:15px;
}

code{
    font-family:
        Consolas,
        "Courier New",
        monospace;
}

:not(pre)>code{
    background:#21262d;
    color:var(--inline-code);
    padding:4px 8px;
    border-radius:6px;
}

/* ===========================================
   HORIZONTAL LINE
=========================================== */

hr{
    border:none;
    height:2px;
    background:#30363d;
    margin:60px 0;
}

/* ===========================================
   LINKS
=========================================== */

a{
    color:#58a6ff;
    text-decoration:none;
}

a:hover{
    text-decoration:underline;
}

/* ===========================================
   NOTES
=========================================== */

.note{
    background:#0f3d2e;
    border-left:6px solid #3fb950;
    padding:20px;
    border-radius:8px;
}

.warning{
    background:#472800;
    border-left:6px solid #d29922;
    padding:20px;
    border-radius:8px;
}

.danger{
    background:#4b1113;
    border-left:6px solid #f85149;
    padding:20px;
    border-radius:8px;
}

/* ===========================================
   SCROLLBAR
=========================================== */

::-webkit-scrollbar{
    width:10px;
}

::-webkit-scrollbar-thumb{
    background:#444;
    border-radius:10px;
}

::-webkit-scrollbar-track{
    background:#111;
}

/* ===========================================
   MERMAID DIAGRAMS STYLING (DARK MODE)
=========================================== */
.mermaid {
    background: #0d1117 !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363d;
    margin: 30px 0;
    display: flex;
    justify-content: center;
}

.mermaid svg {
    max-width: 100% !important;
    height: auto !important;
}

/* Nodes Background & Borders */
.mermaid .node rect,
.mermaid .node circle,
.mermaid .node polygon,
.mermaid .node path,
.mermaid .node ellipse {
    fill: #161b22 !important;
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}

/* Node Text Color */
.mermaid .node .label,
.mermaid .node text,
.mermaid .node span,
.mermaid .node div {
    color: #e6edf3 !important;
    fill: #e6edf3 !important;
}

/* Default Subgraphs (Clusters) */
.mermaid .cluster rect {
    fill: #0d1117 !important;
    stroke: #30363d !important;
    stroke-width: 2px !important;
}

.mermaid .cluster .label,
.mermaid .cluster text {
    fill: #8b949e !important;
    color: #8b949e !important;
    font-weight: bold !important;
}

/* Custom Colored Subgraphs (Red/Green) */
.mermaid .cluster[id*="Without_RAG"] rect,
.mermaid .cluster[id*="Static_Embeddings"] rect {
    fill: #2d1a1a !important;
    stroke: #f85149 !important;
}
.mermaid .cluster[id*="Without_RAG"] .label,
.mermaid .cluster[id*="Without_RAG"] text,
.mermaid .cluster[id*="Static_Embeddings"] .label,
.mermaid .cluster[id*="Static_Embeddings"] text {
    fill: #f85149 !important;
    color: #f85149 !important;
}

.mermaid .cluster[id*="With_RAG"] rect,
.mermaid .cluster[id*="Contextual_Embeddings"] rect {
    fill: #0f3d2e !important;
    stroke: #3fb950 !important;
}
.mermaid .cluster[id*="With_RAG"] .label,
.mermaid .cluster[id*="With_RAG"] text,
.mermaid .cluster[id*="Contextual_Embeddings"] .label,
.mermaid .cluster[id*="Contextual_Embeddings"] text {
    fill: #3fb950 !important;
    color: #3fb950 !important;
}

/* Connecting Lines & Arrows */
.mermaid .edgePath .path {
    stroke: #8b949e !important;
    stroke-width: 1.8px !important;
}

.mermaid .marker,
.mermaid marker {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}

/* Edge Labels (Text on Lines) */
.mermaid .edgeLabel text,
.mermaid .edgeLabel span {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
}

.mermaid .edgeLabel rect {
    fill: #0d1117 !important;
    stroke: none !important;
}

/* Timeline & Sequence Diagram Specifics */
.mermaid .actor {
    stroke: #388bfd !important;
    fill: #161b22 !important;
    rx: 6px;
    ry: 6px;
}
.mermaid text.actor,
.mermaid text.actor > tspan {
    fill: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .actor-line {
    stroke: #30363d !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageLine0,
.mermaid .messageLine1 {
    stroke: #8b949e !important;
    stroke-width: 1.5px !important;
}
.mermaid .messageText {
    fill: #e6edf3 !important;
    stroke: none !important;
}
.mermaid #arrowhead,
.mermaid #crosshead,
.mermaid #filled-head {
    fill: #8b949e !important;
    stroke: #8b949e !important;
}
.mermaid .sequenceNumber {
    fill: #ffffff !important;
    font-weight: 700 !important;
}
.mermaid .note {
    fill: #161b22 !important;
    stroke: #388bfd !important;
    stroke-width: 1.2px !important;
}
.mermaid .noteText,
.mermaid .noteText > tspan {
    fill: #e6edf3 !important;
    color: #e6edf3 !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .labelBox {
    fill: #161b22 !important;
    stroke: #58a6ff !important;
}
.mermaid .labelText,
.mermaid .labelText > tspan {
    fill: #58a6ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopText,
.mermaid .loopText > tspan {
    fill: #79c0ff !important;
    stroke: none !important;
    font-weight: 600 !important;
}
.mermaid .loopLine {
    stroke: #58a6ff !important;
    stroke-width: 1.5px !important;
}
.mermaid .section {
    stroke: #30363d !important;
    fill: #0d1117 !important;
}

/* ===========================================
   CODE BLOCKS HIGH CONTRAST (DARK MODE FIX)
=========================================== */
pre, pre code {
    color: #e6edf3 !important;
}

/* Ensure variables, operators, and punctuation are readable in dark mode */
.token.operator,
.token.punctuation,
.token.property,
.token.variable,
.token.class-name,
.token.constant,
.token.symbol,
.token.tag,
.token.attr-name,
.token.selector,
.token.namespace,
.token.plain-text,
.hljs-variable,
.hljs-template-variable,
.hljs-attribute,
.hljs-tag,
.hljs-regexp,
.hljs-link,
.hljs-name,
.hljs-selector-id,
.hljs-selector-class,
.hljs-punctuation,
.hljs-operator {
    color: #e6edf3 !important;
}

.token.punctuation,
.hljs-punctuation {
    color: #8b949e !important; /* Muted grey for brackets/colons */
}
</style>
# Module 1: How the Web Works: The Lifecycle of a Web Request

## Objective
By the end of this module, you will be able to:
* Explain the step-by-step lifecycle of an HTTP/HTTPS web request.
* Describe how Domain Names are translated to IP Addresses via DNS.
* Explain the TCP three-way handshake and the TLS/mTLS cryptographic handshake.
* Differentiate clearly between Standard TLS (One-Way) and Mutual TLS (mTLS) with sequence diagrams.
* Understand how data packets travel, reassemble, and terminate connections over the internet.
* Distinguish between Transport Security (SSL/TLS, mTLS) and Application Security (JWS, JWE).

---

## Introduction: The Invisible Choreography of the Web

When you type a web address (e.g., `https://www.google.com` or `https://api.example.com`) into your browser or API client and press Enter, a complex set of network operations takes place in milliseconds. 

This process spans multiple layers of the **OSI / Internet Protocol Stack**—from name resolution and connection negotiation to transport encryption and packet routing.

---

## Complete Lifecycle Block Diagram

```mermaid
sequenceDiagram
    autonumber
    participant Client as Client (Browser / API Client)
    participant DNS as DNS Resolver
    participant Server as Web / API Server (Port 443)

    %% Phase 1: DNS Resolution
    rect rgb(22, 37, 56)
    note over Client, DNS: Phase 1: DNS Resolution
    Client->>DNS: Query IP for domain (e.g., api.example.com)
    DNS-->>Client: Return Destination IP (e.g., 142.250.190.36)
    end

    %% Phase 2: TCP Handshake
    rect rgb(19, 40, 30)
    note over Client, Server: Phase 2: TCP Handshake (Layer 4 - Transport)
    Client->>Server: SYN (Synchronize sequence number)
    Server-->>Client: SYN-ACK (Acknowledge & send server sequence)
    Client->>Server: ACK (Connection Established)
    end

    %% Phase 3: TLS / mTLS Handshake
    rect rgb(42, 36, 22)
    note over Client, Server: Phase 3: TLS / mTLS Security Handshake (Layer 5)
    Client->>Server: Client Hello (Supported TLS version & cipher suites)
    Server-->>Client: Server Hello + Server Digital Certificate
    opt Mutual TLS (mTLS)
        Server-->>Client: Request Client Certificate
        Client->>Server: Send Client Certificate & Certificate Verify
    end
    Client->>Server: Key Exchange & Session Key Generation
    note over Client, Server: Secure Encrypted Channel Established (HTTPS)
    end

    %% Phase 4: Encrypted Data Transfer
    rect rgb(36, 29, 53)
    note over Client, Server: Phase 4: Data Transfer & Reassembly (Layer 7 / Layer 4)
    Client->>Server: Encrypted HTTP Request (GET / POST Packets)
    Server-->>Client: Encrypted HTTP Response (HTML / JSON Packets)
    note over Client: Packets reassembled & validated via Checksums
    end

    %% Phase 5: Connection Termination
    rect rgb(28, 33, 41)
    note over Client, Server: Phase 5: Connection Termination (FIN-ACK)
    Client->>Server: FIN (Finished sending)
    Server-->>Client: ACK
    Server-->>Client: FIN (Finished sending)
    Client->>Server: ACK (Socket Closed)
    end
```

---

## Detailed Step-by-Step Lifecycle

### Step 1: DNS Resolution (Domain Name to IP Address)
Computers communicate using numerical addresses called **IP Addresses** (e.g., `142.250.190.36`), while humans prefer alphabetical **Domain Names** (e.g., `www.example.com`).

The **DNS (Domain Name System)** acts as the phonebook of the internet.

#### How DNS Resolution Works
1. **Local Cache Check:** Browser checks local cache and OS cache.
2. **Recursive Resolver Query:** If not found, it queries the ISP's DNS resolver.
3. **Hierarchical Lookup:**
   * **Root Server:** Points to the Top-Level Domain (`.com`) server.
   * **TLD Server:** Points to the Authoritative Name Server for `example.com`.
   * **Authoritative Server:** Returns the target IP address.
4. **Caching:** The IP is cached locally based on the TTL (Time-To-Live).

---

### Step 2: TCP Handshake (Connection Establishment - Layer 4)
Before sending data, a reliable transport connection must be established via **TCP (Transmission Control Protocol)** using a **Three-Way Handshake**:

1. **SYN (Synchronize):** Client sends a packet with `SYN` flag and initial sequence number (*"I want to connect"*).
2. **SYN-ACK (Synchronize-Acknowledge):** Server acknowledges and sends its own sequence number (*"I agree, ready to connect"*).
3. **ACK (Acknowledge):** Client confirms server's sequence number (*"Connected!"*).

---

### Step 3: TLS / mTLS Security Handshake (Transport Encryption - Layer 5)
In modern web & API traffic (**HTTPS**), the TCP handshake is immediately followed by a **TLS (Transport Layer Security)** handshake (formerly known as **SSL**).

```plaintext
[TCP Handshake] ➔ [TLS / mTLS Handshake] ➔ [Encrypted HTTP Data Transfer]
```

#### High-Level Analogy
* **Standard TLS (One-Way):** Like visiting a Bank Website. You check the bank's credentials (SSL certificate with the padlock icon in your browser) to ensure it's not a fake website. However, the bank doesn't know who you are until you log in later with a username/password.
* **Mutual TLS (mTLS / Two-Way):** Like entering a High-Security Government Facility. You check the guard's official badge (Server Certificate), and the guard simultaneously inspects your official ID card (Client Certificate) before unlocking the door. If either certificate is missing or invalid, **the connection is dropped immediately**.

---

#### A. Standard TLS Handshake (One-Way Authentication)
In standard TLS, **only the server's identity is authenticated** using a digital certificate.

```mermaid
sequenceDiagram
    autonumber
    participant Client as Client (Browser / App)
    participant Server as Web Server

    Client->>Server: Client Hello (Supported TLS versions & Ciphers)
    Server-->>Client: Server Hello + Server Certificate (Public Key)
    
    note over Client: Client verifies Server Certificate<br/>against trusted Root CAs (e.g. DigiCert)
    
    Client->>Server: Client Key Exchange (Pre-Master Secret encrypted with Server Public Key)
    
    note over Client, Server: Both compute matching Symmetric Session Keys
    
    Client->>Server: Finished (Encrypted with Session Key)
    Server-->>Client: Finished (Encrypted with Session Key)
    
    note over Client, Server: 🔒 Secure Encrypted Channel Established (Server Authenticated Only)
```

1. **Client Hello:** Client sends supported TLS versions, cipher suites, and a random byte string.
2. **Server Hello & Certificate:** Server responds with chosen cipher suite, server random byte string, and its **SSL/TLS Digital Certificate** (signed by a Certificate Authority like Let's Encrypt).
3. **Key Verification & Generation:** Client validates the certificate chain against trusted Root CAs, then generates a **Pre-Master Secret** encrypted with server's public key.
4. **Session Keys:** Both sides compute matching **Symmetric Session Keys**. All subsequent traffic is encrypted using this session key.

---

#### B. Mutual TLS (mTLS - Two-Way Authentication)
In mTLS, **both the client and server present digital certificates** to authenticate each other at the transport layer.

```mermaid
sequenceDiagram
    autonumber
    participant Client as Microservice / API Client
    participant Server as API Gateway / Server

    Client->>Server: Client Hello (Supported TLS versions & Ciphers)
    Server-->>Client: Server Hello + Server Certificate + Certificate Request
    
    note over Client: Client verifies Server Certificate
    
    Client->>Server: Client Certificate + Client Key Exchange + Certificate Verify
    
    note over Server: Server verifies Client Certificate<br/>against its trusted internal CAs
    
    note over Client, Server: Both compute matching Symmetric Session Keys
    
    Client->>Server: Finished (Encrypted with Session Key)
    Server-->>Client: Finished (Encrypted with Session Key)
    
    note over Client, Server: 🔒 🛡️ Secure Channel Established (Mutually Authenticated)
```

1. **Certificate Request:** The server asks the client: *"Show me your identity certificate."*
2. **Client Certificate & Verify:** The client sends its own X.509 certificate along with a digital signature (`Certificate Verify`) proving ownership of the corresponding private key.
3. **Server Validation:** The server rejects the connection at the network level if the client certificate is invalid, expired, or untrusted.

---

#### C. Detailed Comparison: Standard TLS vs. mTLS

| Feature | Standard TLS (One-Way) | Mutual TLS (mTLS) |
| :--- | :--- | :--- |
| **Authentication** | One-Way (Server authenticated only) | Two-Way (Server AND Client authenticated) |
| **Certificates Required** | 1 (Server Certificate) | 2 (Server Certificate + Client Certificate) |
| **Client Verification Layer** | Application Layer (API Key, JWT, Password) | Transport Layer (Cryptographic Certificate) |
| **Connection Drop Point** | Bad requests drop *after* HTTP connection | Unauthorized clients drop *during* TLS Handshake |
| **PKI Management Overhead** | Low (Server cert issued by public CA) | High (Requires managing & distributing client certs) |
| **Typical Target Audience** | Public Users (Web Browsers, Mobile Apps) | Machine-to-Machine (M2M), Microservices, Financial APIs |

---

> [!IMPORTANT]
> **Transport Security vs. Application Security:**
> * **SSL/TLS & mTLS (Transport Security):** Encrypts the entire network tunnel (pipe) between client and server.
> * **JWS & JWE (Application Security):** Used at the API payload/token layer (Layer 7). 
>   * **JWS (JSON Web Signature):** Digitally signs JSON payloads (e.g. JWT) to verify authenticity and prevent tampering.
>   * **JWE (JSON Web Encryption):** Encrypts JSON payload fields so specific claims remain hidden even inside authorized applications.

---

### Step 4: Data Transfer (Packets & Routing)
Once the secure TLS socket is open, data (HTTP GET/POST requests, JSON payloads, HTML files) is split into small pieces called **packets** (typically ~1,500 bytes).

#### Anatomy of a Packet
1. **Header (Metadata Label):** Source IP, Destination IP, Sequence Number, Port Number (e.g. 443 for HTTPS), and Checksum.
2. **Payload (Data):** The encrypted slice of HTTP data.

#### IP Address vs. MAC Address
* **IP Address (Logical Address):** Dynamic network routing address (like a street address).
* **MAC Address (Physical Address):** Hardware-locked identifier on the Network Interface Card (NIC) used for local hop-by-hop delivery (like a fingerprint).

---

### Step 5: Reassembly & Error Correction
Because packets may travel along different network routes:
* **Reassembly:** The receiver uses TCP sequence numbers to rebuild data in exact order.
* **Checksum & Retransmission:** If checksums indicate corruption or a packet is missing, TCP requests retransmission before delivering data to the application layer.

---

### Step 6: Connection Termination (FIN-ACK Process)
When data exchange is complete, the connection is closed via a **4-Step FIN-ACK Process**:
1. **Client FIN:** Client sends `FIN` (*"Done sending data"*).
2. **Server ACK:** Server acknowledges `FIN`.
3. **Server FIN:** Server sends its own `FIN` (*"Server also done"*).
4. **Client ACK:** Client confirms, releasing socket resources.
