# Submodule 07: Semantic & Episodic Memory Systems

## Objective
By the end of this submodule, you will be able to:
1. Distinguish between **Semantic Memory** (facts/concepts) and **Episodic Memory** (personal experiences & events).
2. Architecture the **3-Stage Pipeline** for Semantic Memory (Encoding $\rightarrow$ Knowledge Graph Storage $\rightarrow$ Graph Traversal Retrieval).
3. Architecture the **3-Stage Pipeline** for Episodic Memory (Encoding $\rightarrow$ Storage/Consolidation $\rightarrow$ Contextual Retrieval).
4. Apply the **5 Core Operational Uses of Episodic Memory in AI** (Planning, Prediction, Problem Solving, Decision Making, Learning).

---

## 1. Cognitive Taxonomy: Semantic vs. Episodic Memory

In cognitive psychology (pioneered by Endel Tulving) and modern AI architecture, long-term memory is split into distinct cognitive functions:

```mermaid
graph TD
    subgraph LongTermMemory ["Long-Term Memory Spectrum"]
        Semantic["1. Semantic Memory<br/>• General Factual Knowledge ('Mental Encyclopedia')<br/>• Impersonal & Objective Facts<br/>• e.g. 'Paris is the capital of France'"]
        Episodic["2. Episodic Memory<br/>• Personal Event Experiences ('Personal Diary')<br/>• Temporal & Spatial Context (What, Where, When)<br/>• e.g. 'My trip to Paris last summer'"]
    end
```

---

## 2. Semantic Memory Systems in AI

Semantic memory stores generalized factual knowledge independent of the specific conversation or event where the fact was acquired.

```mermaid
flowchart LR
    subgraph SemanticPipeline ["3-Stage Semantic Memory Engine"]
        Stage1["1. Encoding<br/>Extract entities, attributes, & relationships from text"] --> Stage2["2. Storage<br/>Consolidate facts into Knowledge Graphs & Vector DBs"]
        Stage2 --> Stage3["3. Retrieval<br/>Graph traversal & reasoning engine answers factual queries"]
    end
```

### The 3 Stages of Semantic Memory
1. **Encoding**: Transforms raw unstructured text into structured entity-attribute-relationship triplets (`Paris` $\xrightarrow{\text{IS\_CAPITAL\_OF}}$ `France`).
2. **Storage**: Consolidates triplets into a Knowledge Graph where entities are nodes and relationships are directional edges.
3. **Retrieval**: Navigates the graph structure to answer factual queries without generating hallucinations.

---

## 3. Episodic Memory Systems in AI

Episodic memory captures **personal experiences** tied to specific timestamps, locations, and multi-turn interaction logs.

```mermaid
sequenceDiagram
    autonumber
    participant User as User
    participant Agent as Agent Episodic Memory
    participant Store as Vector Log Store

    User->>Agent: "Last Tuesday I struggled with calculus integration by parts."
    Agent->>Store: Encode Episode {event: "struggled_calculus", topic: "integration", timestamp: "Tuesday"}
    
    Note over User,Store: One Week Later
    User->>Agent: "Give me some math practice problems."
    Agent->>Store: Contextual Cue Retrieval (topic="math practice")
    Store-->>Agent: Retrieved Episode: "Struggled with calculus integration last Tuesday"
    Agent-->>User: "Here are 3 practice problems focused on integration by parts!"
```

---

## 4. The 5 Operational Uses of Episodic Memory in AI Agents

```mermaid
graph TD
    subgraph EpisodicUses ["5 Operational Uses of Episodic Memory"]
        U1["1. Planning<br/>Uses past interaction templates to structure multi-step task sequences"]
        U2["2. Prediction & Imagination<br/>Simulates hypothetical future outcomes by extrapolating prior episodes"]
        U3["3. Problem Solving<br/>Adapts past support ticket solutions to resolve novel technical errors"]
        U4["4. Decision Making<br/>Evaluates action choices based on past success/failure reward signals"]
        U5["5. Learning from Experience<br/>Re-evaluates past episodes in light of new feedback (Re-consolidation)"]
    end
```

### 1. Planning
Past episodic logs serve as action templates. An autonomous drone or navigation agent recalls past trajectory efficiencies to build optimal route plans.

### 2. Prediction & Imagination
By recombining past episode fragments, an AI marketing agent predicts user responses to novel campaign scenarios based on historical interaction patterns.

### 3. Problem Solving
A technical support agent inspects past resolved support tickets. When a new error occurs, it retrieves the episode where a similar error was fixed and adapts the solution.

### 4. Decision Making
Episodic memory stores outcome evaluations. An AI investment bot samples past market crash episodes to estimate risk metrics for current trade options under uncertainty.

### 5. Learning from Experience (Re-consolidation)
Episodic memories are not static snapshots. When an agent receives new user feedback (*"That advice didn't work"*), it updates the stored episode record to prevent repeating the mistake.

---

## 5. Key Takeaways

1. **Semantic = Facts**: Objective knowledge encyclopedia (`Paris is in France`).
2. **Episodic = Experiences**: Temporal personal diary (`User visited Paris last summer`).
3. **5 Agentic Capabilities**: Episodic memory enables Planning, Prediction, Problem Solving, Decision Making, and Experiential Learning.

---

## Next Steps
Proceed to **[Submodule 08: Procedural Memory and Cognitive Taxonomy Synthesis](08_procedural_memory_and_memory_taxonomy_synthesis.md)** to examine "how-to" skill memory and compare all 3 long-term memory types.
