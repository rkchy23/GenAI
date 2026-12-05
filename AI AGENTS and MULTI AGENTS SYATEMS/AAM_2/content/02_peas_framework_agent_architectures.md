# Submodule 02: PEAS Framework & Agent Architectures

## Objective
By the end of this submodule, you will be able to:
1. Formulate formal specifications for any AI agent using the **PEAS Framework** (**P**erformance Measure, **E**nvironment, **A**ctuators, **S**ensors).
2. Construct detailed PEAS matrices across physical, software, and LLM agent domains.
3. Classify environments across the **7 core environmental properties** (e.g., Deterministic vs. Stochastic, Episodic vs. Sequential).
4. Diagram the complete PEAS perception-action loop.

---

## 1. Introduction to the PEAS Framework

Before writing code, training models, or assembling agentic frameworks, software architects must define a rigorous specification for what the agent is supposed to accomplish and where it operates. 

In AI engineering, this specification blueprint is called the **PEAS Framework**:

```mermaid
graph TD
    subgraph PEASLoop ["PEAS Perception-Action Loop"]
        S["Sensors (Eyes & Ears)<br/>• Cameras, Microphones, APIs, Webhooks"]
        P["Internal Logic / Agent Mind<br/>Evaluates against Performance Measure (P)"]
        A["Actuators (Hands & Feet)<br/>• Motors, Speakers, DB Writes, Tool Calls"]
        E["Environment (The Stage)<br/>• Physical World, Digital System, Database"]

        E -->|Raw Percepts| S
        S -->|Parsed Input| P
        P -->|Action Commands| A
        A -->|State Changes| E
    end
```

### The 4 Elements of PEAS

1. **P — Performance Measure**:
   * *Question*: How do we objectively define and measure whether the agent is succeeding?
   * *Principle*: A single vague objective (e.g., "drive well") leads to unintended failures. Performance measures must balance accuracy, speed, safety, efficiency, and user satisfaction.
2. **E — Environment**:
   * *Question*: What is the arena, platform, or world in which the agent lives and operates?
   * *Principle*: The complexity of the environment dictates the complexity of the agent's internal architecture.
3. **A — Actuators**:
   * *Question*: What mechanisms, tools, or physical instruments does the agent use to affect change in the environment?
   * *Principle*: Actuators define the boundary of the agent's actionable capabilities.
4. **S — Sensors**:
   * *Question*: What devices, endpoints, or perception channels supply data to the agent about the environment?
   * *Principle*: Sensors define the agent's observational bandwidth.

---

## 2. Deep Dive: PEAS Scenarios & Examples

### Scenario 1: Self-Driving Taxi (Physical Autonomous Agent)
* **Performance Measure**: Safety (zero accidents), legal compliance (speed limits, traffic signals), fuel/energy efficiency, transit speed, passenger comfort.
* **Environment**: Public roads, variable weather (rain/fog), unpredictable pedestrians, construction zones, dynamic traffic.
* **Actuators**: Steering wheel motor, throttle control, brake assembly, turn signals, horn, display screen.
* **Sensors**: LiDAR arrays, optical cameras, RADAR sensors, GPS receiver, wheel speed tachometers, inertial measurement units (IMU).

### Scenario 2: Customer Service Chatbot (Digital LLM Agent)
* **Performance Measure**: First-contact resolution rate, user satisfaction score (CSAT), average handling time, accuracy of ticket routing, zero hallucinated policies.
* **Environment**: Customer support portal, web chat widget, CRM database (e.g., Salesforce, Zendesk), knowledge base APIs.
* **Actuators**: UI message renderer, email dispatch engine, CRM account updater API, ticket escalation webhook.
* **Sensors**: User text input prompt, uploaded screenshot images, customer profile DB feeds, active session metadata.

### Scenario 3: Autonomous Warehouse Robot (Industrial Agent)
* **Performance Measure**: Items picked per hour, zero collisions with warehouse staff, battery optimization, order accuracy percentage.
* **Environment**: Structured warehouse floor, shelving racks, moving forklift traffic, human workers, conveyor belts.
* **Actuators**: Electric drive wheels, multi-axis robotic gripper, barcode scanner laser beam, status audio beacon.
* **Sensors**: Overhead optical cameras, wheel rotation encoders, ultrasonic distance sensors, RFID tag readers.

---

## 3. The PEAS Matrix Comparison Table

| Agent System | Performance Measure (P) | Environment (E) | Actuators (A) | Sensors (S) |
| :--- | :--- | :--- | :--- | :--- |
| **Pizza Delivery Agent** | Fast delivery time (<30 mins), food temperature maintenance, order accuracy, customer rating. | City streets, traffic signals, apartment doorsteps, weather. | Vehicle accelerator/brakes, delivery bag thermal heater, SMS notification API. | GPS location tracker, thermal sensors, digital map API, phone camera. |
| **Chess Playing Bot** | Win percentage, grandmaster rating boost, minimal move calculation time. | 8x8 chessboard matrix, strict turn-based rules. | Digital move generator (updating board matrix state). | Board state parser, opponent move listener. |
| **Automated Streetlight** | Energy conservation, optimal road illumination during dark hours. | Public street, changing sun/cloud lighting conditions. | On/off relay switch, dimmer control circuit. | Ambient light sensor (photocell lux meter). |
| **AI Travel Agent (LLM)** | Cost savings for user, minimal layover time, high hotel rating, user preference match. | Flight booking APIs, hotel inventory DBs, user preferences. | Flight booking tool, credit card processing API, itinerary generator. | Natural language prompt parser, flight search API responses, user feedback. |

---

## 4. Classifying Agent Environments (The 7 Properties)

To design an effective agent, you must evaluate the properties of the target environment. AI theory classifies environments along 7 distinct dimensions:

```mermaid
graph LR
    subgraph EnvProperties ["7 Environment Properties"]
        P1["1. Observability: Fully vs. Partially"]
        P2["2. Agents: Single vs. Multi-Agent"]
        P3["3. Predictability: Deterministic vs. Stochastic"]
        P4["4. Memory Reliance: Episodic vs. Sequential"]
        P5["5. Change Rate: Static vs. Dynamic"]
        P6["6. State Representation: Discrete vs. Continuous"]
        P7["7. Rule Knowledge: Known vs. Unknown"]
    end
```

1. **Fully Observable vs. Partially Observable**:
   * *Fully*: The agent's sensors give complete access to the full state of the environment at any time (e.g., Chess).
   * *Partially*: Sensors have noise, blind spots, or missing data (e.g., Self-driving car in heavy fog, or Poker where opponent cards are hidden).
2. **Single-Agent vs. Multi-Agent**:
   * *Single*: The agent operates alone without competing or cooperating entities (e.g., Solitaire card game).
   * *Multi*: Other agents exist in the environment, acting competitively or cooperatively (e.g., Automated stock trading markets).
3. **Deterministic vs. Stochastic**:
   * *Deterministic*: The next state of the environment is completely determined by the current state and the agent's action (e.g., Chess).
   * *Stochastic*: Unpredictability or randomness exists; identical actions in identical states can produce different outcomes (e.g., Driving in traffic).
4. **Episodic vs. Sequential**:
   * *Episodic*: The agent's experience is divided into independent atomic episodes. Current decisions do not affect future episodes (e.g., Defective part classification on an assembly line).
   * *Sequential*: Current decisions affect all future decisions and states (e.g., Chess or long-term financial portfolio management).
5. **Static vs. Dynamic**:
   * *Static*: The environment does not change while the agent is deliberating (e.g., Turn-based Crossword puzzle).
   * *Dynamic*: The environment continuously changes while the agent thinks (e.g., Self-driving car at a busy intersection).
6. **Discrete vs. Continuous**:
   * *Discrete*: Finite, distinct number of states, actions, and percepts (e.g., Chess board positions).
   * *Continuous*: Infinite continuous variables like speed, temperature, spatial coordinates (e.g., Taxi steering angles).
7. **Known vs. Unknown**:
   * *Known*: The rules/laws of the environment are fully understood by the agent (e.g., Video game physics engine).
   * *Unknown*: The agent must explore to learn how the environment works (e.g., Exploring an uncharted planet or new codebase).

---

## 5. Key Takeaways

1. **PEAS is the Blueprint**: Every agent project should begin with a completed PEAS matrix before selecting technologies or writing code.
2. **Environment Shapes Complexity**: Complex environments (Partially Observable, Stochastic, Dynamic, Continuous) require memory, probabilistic reasoning, and adaptive planning.
3. **LLM Agents Operate in Hybrid Worlds**: Modern LLM agents typically operate in partially observable, sequential, dynamic, software environments via text and API sensors/actuators.

---

## Next Steps
Proceed to **[Submodule 03: Agent Types — Simple and Model-Based Reflex](03_agent_types_simple_and_model_based_reflex.md)** to explore how reflex architectures operate with and without internal memory.
