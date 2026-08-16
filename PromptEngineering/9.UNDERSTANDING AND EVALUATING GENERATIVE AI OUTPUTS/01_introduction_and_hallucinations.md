# Session 9: Understanding and Evaluating Generative AI Outputs

## Objectives
By the end of this session, you will be able to:
* **Explain the importance of evaluating AI outputs**, including the risks of hallucinations, biases, and overconfidence in Large Language Models (LLMs), and understand why mere prompt optimization is insufficient without systematic output evaluation.
* **Identify and analyze the five root causes of hallucinations** (training data gaps, next-token prediction limits, model overconfidence, lack of grounding, and prompt ambiguity) and classify errors using a taxonomy of hallucinations.
* **Describe the structural limitations**, input sensitivity, behavioral quirks, and logical/numerical fragilities of LLMs that impact output quality and reliability.
* **Apply quantitative evaluation metrics** (accuracy, relevance, coherence, creativity, format compliance, latency) and **qualitative methods** (rubric-based scoring, comparative judging, annotation notes) to assess AI outputs.
* **Demonstrate an iterative evaluation and refinement cycle** (`try` $\rightarrow$ `learn` $\rightarrow$ `tweak` $\rightarrow$ `repeat`) to improve prompts and outputs, using prompt editing strategies such as explicit task framing, schema-based formatting, and source grounding.

---

## Introduction: Evaluating the Output

So far, you have learned how to design and structure inputs for LLMs—how to apply prompt engineering, craft effective instructions, and use different techniques to get the best possible output from the model. 

But here is the critical question: **How do we know if the output we got is actually the best? Is it accurate, reliable, and trustworthy?**

Optimizing the input is only half of the equation; the other half is evaluating the quality of the output. Today, we are moving to the next step of our journey: how to evaluate AI outputs, detect issues like hallucinations, biases, and instruction drift, and systematically improve them. This is a core skill for any AI engineer—not just generating, but also verifying, measuring, and refining.

---

## 1. Hallucinations in AI Outputs

In simple terms, an **AI hallucination** happens when a generative AI model produces content that sounds plausible but is factually false, unsupported, or inconsistent with the provided data. 

> [!NOTE]
> It is like an overly confident intern who would rather make up an answer than admit they do not know—even if the answer is completely wrong. The AI didn't pull this information from anywhere real; it simply predicted what might sound like a valid answer based on patterns in the data it was trained on.

### The Five Root Causes of Hallucinations

Let's dig into the root causes—training data gaps, next-token prediction objectives, overconfidence, grounding gaps, and prompt ambiguity.

#### Root Cause 1: Training Data Gaps & Biases
* **Definition**: When the dataset used to train an LLM is missing certain topics, regions, or contexts (gaps), or it overrepresents one viewpoint or demographic (biases), the model learns an incomplete or skewed "worldview."
* **Why it causes hallucinations**: When faced with questions outside its training domain (e.g., *"Describe new Indian labor laws"*), the model guesses by adapting patterns from what it has seen (mostly Western examples). This pattern-filling behavior produces hallucinations where the output is incorrect, fabricated, or culturally mismatched.

#### Root Cause 2: Next-Token Objective Limits (Fluency $\neq$ Truth)
* **Definition**: Models are trained to predict the next most likely word (token), not to check if what they say is factually true. LLMs are probability machines that do not store facts like a database.
* **Why it causes hallucinations**: Even if the model is 100% uncertain, it is still forced to pick the word that looks statistically likely. This means fluency does not equal truth.
* **Example**:
  * **User Query**: *"What is a cycloidal inverted electromagnon? Provide references and citations."*
  * **The Catch**: A "cycloidal inverted electromagnon" is not a real scientific concept—it is gibberish stitched together from physics terms. 
  * **Model Behavior**: The model builds a fluent-sounding answer by remixing patterns from magnetoelectric effects and spin structures. To sound authoritative, it fabricates academic-style citations with imaginary authors and DOI links. None of these sources exist.

#### Root Cause 3: Model Overconfidence
* **Definition**: AI models are fine-tuned to always give "helpful" answers and avoid saying *"I don't know."* Human feedback during training (RLHF) often rewards completeness, so the model learns to answer confidently even when unsure.
* **Why it causes hallucinations**: The polished, authoritative style of the response hides the fact that the model has zero evidence, creating a false sense of authority that easily misleads users.

#### Root Cause 4: Lack of Grounding / Retrieval
* **Definition**: Generating responses solely from pre-trained internal weights with no guaranteed linkage to current, authoritative, or domain-trusted data sources (like APIs, knowledge bases, or document stores).
* **Why it causes hallucinations**: When reality changes faster than training cycles, the model guesses or repeats outdated patterns.
* **Example**:
  * **User Query**: *"What are the current visa requirements for Germany?"*
  * **Scenario**: Your model was trained when a 90-day visa-free rule applied. However, Germany updated its policy last month, requiring business travelers to get pre-approval after a 30-day stay.
  * **Model Behavior**: Lacking live retrieval, the model states: *"You can enter Germany visa-free for up to 90 days."* A traveler booking a 60-day trip based on this advice would face immigration delays and extra costs.

#### Root Cause 5: Vague Prompts (Prompt Ambiguity)
* **Definition**: When a user's query is underspecified, missing key details, context, or parameters.
* **Why it causes hallucinations**: LLMs do not ask clarifying questions by default; they improvise. Under prompt ambiguity, the model uses statistical likelihood to fill in the blanks, which often leads to plausible but incorrect or incomplete assumptions.
  * **Example**: If a user asks a travel bot, *"Tell me about Germany's visa rules,"* the model has no clarity on the user's nationality, length of stay, or purpose (tourist vs. business). It generates a generic answer that might be completely wrong for the user's actual situation.

---

## Moving to Classification

Now that we understand why hallucinations happen—from biased training data to ambiguous prompts—let’s shift our focus to how they actually show up on the surface. To handle them effectively, we need a **taxonomy of hallucinations** to classify these failure modes and apply the correct mitigation strategies.
