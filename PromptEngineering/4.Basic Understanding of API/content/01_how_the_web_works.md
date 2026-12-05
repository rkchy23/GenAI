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
    actor Client as Client (Browser / API Client)
    participant DNS as DNS Resolver
    participant Server as Web / API Server (Port 443)

    %% Phase 1: DNS Resolution
    rect rgb(235, 245, 255)
    note over Client, DNS: Phase 1: DNS Resolution
    Client->>DNS: 1. Query IP for domain (e.g., api.example.com)
    DNS-->>Client: 2. Return Destination IP (e.g., 142.250.190.36)
    end

    %% Phase 2: TCP Handshake
    rect rgb(240, 255, 240)
    note over Client, Server: Phase 2: TCP Handshake (Layer 4 - Transport)
    Client->>Server: 3. SYN (Synchronize sequence number)
    Server-->>Client: 4. SYN-ACK (Acknowledge & send server sequence)
    Client->>Server: 5. ACK (Connection Established)
    end

    %% Phase 3: TLS / mTLS Handshake
    rect rgb(255, 245, 235)
    note over Client, Server: Phase 3: TLS / mTLS Security Handshake (Layer 5)
    Client->>Server: 6. Client Hello (Supported TLS version & cipher suites)
    Server-->>Client: 7. Server Hello + Server Digital Certificate
    opt Mutual TLS (mTLS)
        Server-->>Client: 8. Request Client Certificate
        Client->>Server: 9. Send Client Certificate & Certificate Verify
    end
    Client->>Server: 10. Key Exchange & Session Key Generation
    note over Client, Server: Secure Encrypted Channel Established (HTTPS)
    end

    %% Phase 4: Encrypted Data Transfer
    rect rgb(255, 240, 245)
    note over Client, Server: Phase 4: Data Transfer & Reassembly (Layer 7 / Layer 4)
    Client->>Server: 11. Encrypted HTTP Request (GET / POST Packets)
    Server-->>Client: 12. Encrypted HTTP Response (HTML / JSON Packets)
    note over Client: Packets reassembled & validated via Checksums
    end

    %% Phase 5: Connection Termination
    rect rgb(245, 245, 245)
    note over Client, Server: Phase 5: Connection Termination (FIN-ACK)
    Client->>Server: 13. FIN (Finished sending)
    Server-->>Client: 14. ACK
    Server-->>Client: 15. FIN (Finished sending)
    Client->>Server: 16. ACK (Socket Closed)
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
    actor Client as Client (Browser / App)
    participant Server as Web Server

    Client->>Server: 1. Client Hello (Supported TLS versions & Ciphers)
    Server-->>Client: 2. Server Hello + Server Certificate (Public Key)
    
    note over Client: Client verifies Server Certificate<br/>against trusted Root CAs (e.g. DigiCert)
    
    Client->>Server: 3. Client Key Exchange (Pre-Master Secret encrypted with Server Public Key)
    
    note over Client, Server: Both compute matching Symmetric Session Keys
    
    Client->>Server: 4. Finished (Encrypted with Session Key)
    Server-->>Client: 5. Finished (Encrypted with Session Key)
    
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
    actor Client as Microservice / API Client
    participant Server as API Gateway / Server

    Client->>Server: 1. Client Hello (Supported TLS versions & Ciphers)
    Server-->>Client: 2. Server Hello + Server Certificate + Certificate Request
    
    note over Client: Client verifies Server Certificate
    
    Client->>Server: 3. Client Certificate + Client Key Exchange + Certificate Verify
    
    note over Server: Server verifies Client Certificate<br/>against its trusted internal CAs
    
    note over Client, Server: Both compute matching Symmetric Session Keys
    
    Client->>Server: 4. Finished (Encrypted with Session Key)
    Server-->>Client: 5. Finished (Encrypted with Session Key)
    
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
