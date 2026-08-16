# Module 1: How the Web Works: The Lifecycle of a Web Request

## Objective
By the end of this module, you will be able to:
* Explain the 5-step lifecycle of a web request.
* Describe how Domain Names are translated to IP Addresses via DNS.
* Explain the TCP three-way handshake and describe how data packets travel over the internet.

---

## Introduction: The Invisible Choreography of the Web

When you type a web address (e.g., `www.google.com` or `codingninjas.com`) into your browser and press Enter, the page appears within seconds. While it feels instantaneous, a complex set of network operations takes place behind the scenes to fetch data from a remote server and display it on your screen.

This process is coordinated by the **Internet Protocol Stack** and is broken down into five distinct steps.

---

## The 5 Steps of a Web Request

```plaintext
[Domain Name] ➔ [1. DNS Resolution] ➔ [2. TCP Handshake] ➔ [3. Packet Data Transfer] ➔ [4. Reassembly] ➔ [5. TCP Termination]
```

### Step 1: DNS Resolution (Domain Name to IP Address)
Computers and routers communicate using numerical coordinates called **IP Addresses** (e.g., `142.250.190.36`), while humans prefer alphabetical **Domain Names** (e.g., `www.google.com`).

The **DNS (Domain Name System)** acts as the phonebook of the internet, translating human-readable domain names into machine-readable IP addresses.

#### How DNS Resolution Works
1. You type `www.example.com` into your browser.
2. The browser searches its local DNS cache to see if you have visited the site recently.
3. If it is not cached, the browser queries a **Recursive Resolver** (typically hosted by your Internet Service Provider).
4. If the resolver does not know the IP, it queries a hierarchy of DNS root servers:
   * **Root Server:** Directs the query to the Top-Level Domain (TLD) server (e.g., `.com` TLD server).
   * **TLD Server:** Directs the query to the Authoritative Name Server for that specific domain.
   * **Authoritative Server:** Returns the final destination IP address.
5. The resolver sends the IP address back to your computer, and the browser caches it for future requests.

---

### Step 2: TCP Handshake (Connection Establishment)
Once your browser has the destination IP address, it must establish a reliable communication channel. This is done via **TCP (Transmission Control Protocol)** using a **Three-Way Handshake**.

#### The Three-Way Handshake
1. **SYN (Synchronize):** The client sends a synchronize packet to the server to establish a sequence numbering base. (*"Hey, I want to talk. Here's my starting token."*)
2. **SYN-ACK (Synchronize-Acknowledge):** The server acknowledges the request and returns its own starting sequence number. (*"I hear you. I'm ready too. Here is my token."*)
3. **ACK (Acknowledge):** The client sends an acknowledgment packet to confirm the connection is active. (*"Got it. Let's start the conversation."*)

Once the `ACK` is received, a socket connection is opened, and data transfer can begin.

---

### Step 3: Data Transfer (Breaking and Sending Packets)
Large assets (HTML files, images, CSS sheets, videos) cannot be sent over the wire as a single block. The protocol splits data into small pieces called **packets** (typically around 1,500 bytes each).

#### Anatomy of a Packet
Each packet consists of two main parts:
1. **Header (Metadata Label):** Contains routing instructions including the Source IP, Destination IP, sequence number (to ensure order), protocol type (TCP or UDP), and error-checking checksums.
2. **Payload (Actual Data):** The raw slice of the file being sent.

#### IP Address vs. MAC Address
* **IP Address (Logical Address):** Similar to a mailing address. It is dynamic and changes depending on the network you connect to (Wi-Fi, cellular, work network).
* **MAC Address (Physical Address):** Similar to a fingerprint. The Media Access Control address is a permanent, hardware-locked identifier assigned to your device's Network Interface Card (NIC) at the factory. It never changes.

---

### Step 4: Reassembly & Error Correction
Because network paths vary, packets may travel along different routes and arrive at the destination **out of order** or get lost along the way.

* **Reassembly:** The receiver reads the sequence numbers in the packet headers to rebuild the data in the correct order.
* **Error Checking & Retransmission:** If a packet checksum indicates corruption, or if a packet is missing, the receiver sends a request to the sender to retransmit the missing packet.
* **Rendering:** Once all packets are collected and reassembled, the browser compiles the code to display the webpage.

---

### Step 5: Connection Termination
Once all data has been transferred, both the client and the server cleanly close the connection to release system resources. This is executed via a **4-Step FIN-ACK Process**:

1. **Client FIN:** The client sends a packet with the `FIN` (Finish) flag set. (*"I have no more data to send."*)
2. **Server ACK:** The server returns an `ACK` (Acknowledgment) packet. (*"Understood."*)
3. **Server FIN:** Once it finished sending its last data packets, the server sends a `FIN` packet. (*"I am also done sending data."*)
4. **Client ACK:** The client sends a final `ACK` packet. (*"Acknowledged. Bye."*)

The connection is now officially terminated.
