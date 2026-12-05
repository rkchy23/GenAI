# 05. Layered (Hybrid) Architectures

[← Previous Module: 04. BDI Architecture](04_bdi_architecture_beliefs_desires_intentions.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. CoALA: Cognitive Architectures for Language Agents →](06_coala_cognitive_architecture_for_language_agents.md)

---

## 1. Concept and Motivation

**Layered (Hybrid) Architectures** are a sophisticated approach to building intelligent agents that combine the strengths of both reactive and deliberative systems. The core idea is to structure the agent's control system into distinct layers, each responsible for a different level of abstraction and a specific type of behavior.

This layered approach is designed to overcome the primary weaknesses of purely reactive and purely deliberative agents:
* **Reactive agents** are fast and responsive but lack long-term planning and can appear aimless.
* **Deliberative agents** are goal-oriented and can solve complex problems but are slow, computationally expensive, and struggle in dynamic, rapidly changing environments.

By integrating these paradigms, a hybrid agent can both react instantly to immediate threats and engage in thoughtful, long-term planning to achieve complex goals.

---

## 2. The Three Key Layers

While the specific number and purpose of layers can vary, a common model for layered architectures includes three levels:

```
┌─────────────────────────────────────────────────────────┐
│     DELIBERATIVE LAYER (The "Grandmaster")             │
│     • High-Level Goal Management & Long-Term Planning  │
│     • Slow Execution, Deep Strategic Reasoning         │
└────────────────────────────┬────────────────────────────┘
                             │  Top-Down Delegation
                             ▼
┌─────────────────────────────────────────────────────────┐
│     SEQUENCER / BEHAVIORAL LAYER (The "Habit")          │
│     • Routine Sub-routine Coordination & Scripting     │
│     • Medium Execution Speed, Tactical Management       │
└────────────────────────────┬────────────────────────────┘
                             │  Execution Directives
                             ▼
┌─────────────────────────────────────────────────────────┐
│     REACTIVE LAYER (The "Instinct")                    │
│     • Real-time Reflexes & Emergency Brakes             │
│     • Instant Execution, Direct Stimulus -> Action      │
└─────────────────────────────────────────────────────────┘
```

### 1. The Reactive Layer (The "Instinct")
This is the lowest and fastest layer. It is directly connected to the agent's sensors and actuators and is responsible for low-level, real-time responses. This layer operates on a simple stimulus-response model, similar to a reactive agent. It handles immediate, time-critical tasks without any complex reasoning.
* **Autonomous Vehicle Example**: This layer's job is to apply the brakes instantly if an object suddenly appears in the road. It doesn't need to "think" about why or what the object is; it just reacts.

### 2. The Sequencer/Behavioral Layer (The "Habit")
This middle layer acts as an intermediary, managing routine behaviors and coordinating a sequence of actions to achieve a short-term goal. It operates at a higher level than the reactive layer, but it still doesn't engage in deep, abstract planning. It often uses pre-compiled routines or a simple script to execute a series of steps.
* **Autonomous Vehicle Example**: This layer manages the process of a lane change. It handles the sequence of checking mirrors, signaling, and turning the wheel in a smooth, coordinated manner. It responds to the deliberative layer's command to "change lanes" but handles tactical execution itself.

### 3. The Deliberative Layer (The "Grandmaster")
This is the highest and slowest layer. It is responsible for long-term strategic planning, complex reasoning, and goal management. This layer maintains a world model, considers multiple options, and formulates a multi-step plan to achieve a high-level goal. It then passes down sub-goals or specific instructions to the lower layers for execution.
* **Autonomous Vehicle Example**: This layer is responsible for planning the entire route from point A to point B. It considers traffic, road conditions, and fuel stops to create an optimal long-term plan, delegating to lower layers for execution.

---

## 3. The LLM as the Three Layers

In an LLM-based agent, the layered architecture is not about different physical pieces of code but rather about **different modes of operation for the large language model itself**. The LLM acts as the central brain that can switch its behavior to function in each of the three layers:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        LLM LAYERED OPERATION                           │
├────────────────────────────────────────────────────────────────────────┤
│ 1. REACTIVE MODE (Reflex):                                             │
│    • Keyword triggers, direct safety classification, hard timeouts.   │
│    • Low-latency cached outputs or direct prompt bypass.              │
│                                                                        │
│ 2. BEHAVIORAL MODE (Routine):                                          │
│    • ReAct execution of pre-defined tool invocation scripts.          │
│    • Step-by-step procedure execution (e.g. search -> fetch -> format) │
│                                                                        │
│ 3. DELIBERATIVE MODE (Strategist):                                     │
│    • High-level task decomposition and goal reformulation.             │
│    • Multi-agent orchestration and dynamic workflow creation.         │
└────────────────────────────────────────────────────────────────────────┘
```

1. **Reactive Layer (The Reflex)**: The LLM provides an immediate, low-latency response without deep reasoning or tool use. Triggered by specific prompts or external state checks (e.g., customer support bot instantly confirming receipt of an issue or safety classifier blocking toxic input).
2. **Sequencer/Behavioral Layer (The Routine)**: The LLM follows a pre-defined script or instructions to achieve a short-term goal using a ReAct loop. (e.g., when asked to find a restaurant, it sequentially executes `get_location` -> `search_restaurants` -> `filter_results`).
3. **Deliberative Layer (The Strategist)**: The LLM uses its full reasoning power for long-term strategic planning. It breaks down ambiguous goals, evaluates trade-offs, and formulates dynamic plans from scratch (e.g., planning a multi-week vacation itinerary or delegating sub-tasks across specialized AI subagents).

---

## 4. Control Flow: Bottom-Up Activation vs. Top-Down Delegation

* **Top-Down Delegation**: The deliberative layer sets the overall goal and delegates tasks to the behavioral layer. The behavioral layer then uses its tools to execute steps, while the reactive layer handles low-level needs.
* **Bottom-Up Activation**: An urgent observation from a tool (e.g., an error code, safety violation, or obstacle detection) causes the orchestration engine to immediately bypass higher-level planning and trigger a reactive response.

---

## 5. Summary & Transition

Layered hybrid architectures effectively solve the speed vs. foresight tension by stacking instincts below strategies. However, when placing a powerful LLM at the core of an agent, standard layered carriage frameworks can hold the jet engine back. 

This brings us to **CoALA (Cognitive Architectures for Language Agents)**—a modern blueprint designed specifically around LLMs, integrating memory, action spaces, and decision-making cycles from cognitive science.

---

[← Previous Module: 04. BDI Architecture](04_bdi_architecture_beliefs_desires_intentions.md) | [Master Navigation Summary](summary.md) | [Next Module: 06. CoALA: Cognitive Architectures for Language Agents →](06_coala_cognitive_architecture_for_language_agents.md)
