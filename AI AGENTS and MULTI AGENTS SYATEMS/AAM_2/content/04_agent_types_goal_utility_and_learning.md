# Submodule 04: Agent Types — Goal, Utility, & Learning Agents

## Objective
By the end of this submodule, you will be able to:
1. Explain the architectural components of **Goal-Based Agents** and how explicit target states drive proactive planning.
2. Explain how **Utility-Based Agents** resolve trade-offs between competing goals using mathematical utility functions.
3. Deconstruct the 4 core components of **Learning Agents** (**Critic**, **Learning Element**, **Performance Element**, **Problem Generator**).
4. Relate utility scoring and learning loops to modern LLM technique sets (System Prompts, RLHF, and Self-Refinement).

---

## 1. Goal-Based Agents (Proactive Target-Driven Systems)

While model-based agents maintain an internal state, they still act based on fixed condition-action rules. A **Goal-Based Agent** introduces an explicit representation of target **Goals** ("what success looks like") and evaluates future sequences of actions to reach that goal state.

```mermaid
graph TD
    subgraph Environment ["Environment"]
        E[World State]
    end

    subgraph GoalBasedAgent ["Goal-Based Agent"]
        Sensors -->|Percepts| State["Update Internal State"]
        Goal["Target Goal State<br/>(e.g., 'Package at 123 Main St')"]
        
        State --> Planner["Planning & Search Module<br/>(Simulates Future Actions)"]
        Goal --> Planner
        
        Planner --> Actuators
    end

    E --> Sensors
    Actuators -->|Planned Action| E
```

### Key Components
* **Goal State**: A formal definition of target conditions (e.g., `destination == '123 Main St'`).
* **Planning Module**: Search algorithms ($A^*$, Monte Carlo Tree Search, or LLM reasoning) that project future states resulting from candidate actions.
* **Proactive Adaptability**: If a roadblock occurs, the agent does not wander aimlessly; it calls its planner module to generate an alternative route to the target goal.

---

## 2. Expanded Example: The Courier Delivery Robot

Imagine an autonomous package delivery robot in an urban environment.

```mermaid
sequenceDiagram
    autonumber
    participant Robot as Courier Robot Logic
    participant Sensors as GPS & Camera Sensors
    participant Planner as Route Planner Module
    participant Env as City Streets

    Robot->>Sensors: Read Current Location (Warehouse)
    Sensors-->>Robot: State = Warehouse
    Robot->>Planner: Generate plan to target: 123 Main Street
    Planner-->>Robot: Plan = [Go North 500m, Turn East on Elm St, Arrive]
    
    Robot->>Env: Execute Step 1: Go North 500m
    Sensors->>Robot: PERCEPT: Roadblock on Elm St! (Road Construction)
    
    Note over Robot,Planner: Replanning Loop Triggered
    Robot->>Planner: Replan from current location to 123 Main St avoiding Elm St
    Planner-->>Robot: New Plan = [Detour via Oak St, Turn South on Main St]
    Robot->>Env: Execute New Plan -> Target Achieved!
```

---

## 3. Utility-Based Agents (Trade-off & Value Optimization)

A goal-based agent only asks: *"Does this action reach the goal?"* (a binary YES/NO). 

However, in complex real-world scenarios, there are multiple paths to a goal, each with varying quality, cost, speed, and safety. A **Utility-Based Agent** uses a mathematical **Utility Function** $U(s)$ to measure *"how desirable"* a given state $s$ is, allowing it to optimize trade-offs between competing factors.

```mermaid
graph TD
    subgraph UtilityAgent ["Utility-Based Agent"]
        State["Current World State"] --> Eval["Utility Function Evaluator U(s)"]
        Goal["Goal State"] --> Eval
        
        subgraph TradeoffEngine ["Multi-Factor Weighting"]
            Cost["Cost Metric (w1)"]
            Time["Time Metric (w2)"]
            Comfort["User Preference (w3)"]
        end
        
        TradeoffEngine --> Eval
        Eval --> Decision["Select Action with Maximum Expected Utility (MEU)"]
    end
```

### The Math of Utility Decisions
The agent calculates the Expected Utility $EU(a)$ of each potential action $a$:
$$EU(a) = \sum_{s'} P(s' \mid s, a) \cdot U(s')$$

Where:
* $P(s' \mid s, a)$ is the probability of transitioning to state $s'$ from state $s$ given action $a$.
* $U(s')$ is the utility value assigned to state $s'$.

---

## 4. Case Study: The AI Travel Agent

Suppose a user requests: *"Book me a flight from New York to London."*

```mermaid
flowchart TD
    Req[User Request: Flight NY to London] --> Search[API Tool Search Returns 2 Valid Flights]
    
    Search --> OptA["Option A: Direct Flight<br/>• Cost: $1,200<br/>• Layovers: 0<br/>• Duration: 7 hours<br/>• Airline Rating: 4.8/5"]
    Search --> OptB["Option B: Connecting Flight<br/>• Cost: $450<br/>• Layovers: 2<br/>• Duration: 18 hours<br/>• Airline Rating: 3.2/5"]

    OptA --> UtilEval["Utility Function Evaluation"]
    OptB --> UtilEval

    UtilEval -->|Strict Budget Mode Prompt| ChoiceB["Select Option B (Utility prioritizes lowest cost)"]
    UtilEval -->|Executive Traveler Mode Prompt| ChoiceA["Select Option A (Utility prioritizes speed & direct flight)"]
```

### Embedding Utility Functions into Modern LLM Prompts
Engineers embed utility criteria directly into LLM System Prompts to enforce nuanced decisions:

```text
SYSTEM PROMPT:
You are an AI Travel Utility Agent. When evaluating travel options, select the option 
that maximizes the following Utility Score formula:
Utility Score = (100 - Price / 15) + (50 - Layover_Hours * 10) + (Rating * 10)

Compare candidates, output their calculated utility scores, and choose the maximum option.
```

---

## 5. Learning Agents (Continuous Self-Improvement)

A **Learning Agent** is designed to operate in initially unknown environments and improve its performance over time. It decouples execution from evaluation through 4 specialized functional modules:

```mermaid
graph TD
    subgraph Environment ["Environment"]
        E[World State]
    end

    subgraph LearningAgent ["Learning Agent Architecture"]
        Sensors -->|Percepts| Critic["1. Critic<br/>(Evaluates performance against standards)"]
        Sensors -->|Percepts| PE["3. Performance Element<br/>(Selects external actions)"]
        
        Critic -->|Feedback Signal| LE["2. Learning Element<br/>(Modifies rules & internal model)"]
        LE -->|Rule Updates| PE
        
        LE --> PG["4. Problem Generator<br/>(Suggests new exploratory actions)"]
        PG --> PE
        
        PE --> Actuators
    end

    E --> Sensors
    Actuators -->|Actions| E
```

### The 4 Modules of a Learning Agent
1. **Critic**: Observes environmental feedback and measures agent performance against an external benchmark.
2. **Learning Element**: Takes feedback from the critic and modifies the agent's internal rules/parameters to improve future behavior.
3. **Performance Element**: The operational logic that selects and executes external actions.
4. **Problem Generator**: Suggests novel exploratory actions that lead to new experiences rather than repeating known suboptimal paths (Exploration vs. Exploitation).

---

## 6. Real-World Example: Video Game AI (Super Mario)

```mermaid
sequenceDiagram
    autonumber
    participant Mario as Performance Element (Mario)
    participant Game as Game Environment
    participant Critic as Critic Module
    participant Learner as Learning Element

    Mario->>Game: Walk Forward
    Game-->>Mario: Enemy (Goomba) collides with Mario -> Mario Dies!
    Critic->>Learner: Strong Negative Reward Signal (-100 Points)
    Learner->>Mario: Update Rule: IF Enemy ahead AND moving close THEN Jump!
    
    Note over Mario,Game: Episode 2
    Mario->>Game: Walk Forward -> Detect Goomba -> Execute Jump!
    Game-->>Mario: Successfully cleared Goomba + Survived!
    Critic->>Learner: Positive Reward Signal (+50 Points)
    Learner->>Mario: Reinforce Jump Rule!
```

---

## 7. Comparative Architectural Matrix

| Dimension | Goal-Based Agent | Utility-Based Agent | Learning Agent |
| :--- | :--- | :--- | :--- |
| **Decision Focus** | Target state attainment (Binary: Goal reached or not). | Quality optimization (Continuous score $U(s)$ trade-offs). | Long-term performance improvement over episodes. |
| **Key Mechanism** | Search & Planning algorithms ($A^*$, MCTS, LLM ReAct). | Multi-attribute utility functions, probabilistic scoring. | Critic feedback, parameter updates, exploration generator. |
| **Handling Trade-offs** | Weak — treats all paths that reach the goal equally. | Exceptional — explicitly weighs cost vs. speed vs. quality. | High — learns optimal trade-offs over time via trial. |
| **Modern LLM Counterpart** | ReAct planning loops decompose user queries into step goals. | Multi-factor prompt constraints & weighted scoring models. | RLHF (Human Feedback), DPO, Self-Refinement / Critique loops. |

---

## 8. Key Takeaways

1. **Goal-Based = Proactive**: Replaces simple reactive lookup tables with target state planning.
2. **Utility-Based = Optimal Trade-offs**: Evaluates relative state desirability to make human-like trade-off decisions under constraints.
3. **Learning = Adaptation**: Incorporates a Critic and Problem Generator to iteratively improve performance without manual code rewrites.

---

## Next Steps
Proceed to **[Submodule 05: Four Pillars — Perception and Multimodal Senses](05_four_pillars_perception_and_multimodal_senses.md)** to inspect how modern LLM agents perceive and ingest unstructured text, visual data, audio, and database tables.
