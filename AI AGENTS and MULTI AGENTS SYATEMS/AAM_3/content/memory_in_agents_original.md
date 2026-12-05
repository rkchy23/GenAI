SUMMARY: MEMORY IN AI AGENTS 
Objective: 
By the end of this session, students will be able to: 
1. Explain why memory is essential for AI agents and how it enables context-awareness, 
personalization, and learning. 
2. Differentiate between traditional AI memory and modern agentic AI memory, highlighting their 
strengths and limitations. 
3. Understand key memory types in AI agents — short-term, long-term (episodic, semantic, 
procedural) — and how they support intelligent behavior. 
4. Explore common techniques for storing and retrieving memory, including vector databases and 
knowledge graphs. 
5. Identify major challenges in memory for AI agents, such as forgetting, hallucinations, privacy, 
and scalability. 
In the previous session, we explored how to build AI agents and looked at their simple architecture. We 
saw how agents perceive input, reason, and act. Today, we are going to dig deeper into one of the core 
components that truly supercharges an AI agent - its memory. 
Imagine an LLM-based AI agent as a junior travel consultant. This consultant has read 
thousands of travel guides, airline policies, and hotel reviews, so they are extremely 
knowledgeable. But without memory, every client interaction is treated as a fresh start. They 
may answer questions accurately, but they forget previous searches, preferences, and bookings, 
so the user has to repeat information every time. 
Now, imagine this consultant could remember all past trips, user preferences, and search 
history — just like the human brain uses short-term, long-term, and working memory. 
Suddenly, the consultant can: 
● Recall the user’s preferred airlines, seating choices, and frequent destinations 
● Track multi-step trip planning: flights → hotels → local transport → sightseeing 
● Anticipate needs and proactively suggest upgrades, travel insurance, or activities 
The answer lies in one of the core components that supercharge an AI agent — its memory. Memory 
allows the agent to retain past interactions, learn from experiences, maintain context, and 
personalize actions. Essentially, it is what makes an AI agent feel smart, adaptive, and human-like in 
real-world applications. 
Why do we need memory in AI Agents: 
Let’s start by imagining that the human brain is analogous to what we have in LLM-based AI agents. In 
this analogy, the LLM acts as the brain of the AI agent — it processes information, reasons, and 
generates responses based on the knowledge it has acquired." 
"Now, imagine if a human had no memory. Even with a perfectly functioning brain, they would become 
static and reactive — unable to recall past experiences, learn from feedback, or plan for the future. Every 
decision would be made in isolation, and every interaction would feel repetitive and disconnected." 
"Similarly, an AI agent without memory can process tasks and respond to prompts, but it cannot maintain 
context, track ongoing tasks, or personalize experiences. The brain of the agent is powerful, but 
without memory, it is limited to one-off reactions." 
Memory in AI agents is like a special notebook or internal diary that the AI keeps. This notebook 
allows the AI to remember things from the past, so it can behave smarter, more helpful, and more 
human-like. 
Imagine we have an AI agent called “HealthMate”. It helps users track their health, gives reminders, 
suggests exercises, and answers medical queries (like a personal digital health coach). 
We’ll see how memory powers HealthMate in three ways. 
1. Contextual Continuity – Holding the Thread of the Conversation 
Conversations with AI are rarely “one-shot.” You don’t just ask once and leave. Real-life interactions 
happen in multiple steps, across different times. Memory ensures the AI remembers what was said 
earlier so you don’t have to repeat yourself every time. 
Let says 
● Morning: You say, “Set a reminder for my 10 AM medicine.” 
● Afternoon: You add, “Also, remind me to take my vitamins after lunch.” 
● Evening: You ask, “Can you show me all my reminders for today?” 
Without memory: The AI would treat these as separate, isolated requests. You’d need to restate all 
reminders each time. Frustrating! 
With memory: HealthMate chains these together into one coherent schedule for your day. It can even 
add context: 
● “Here are your reminders today: 10 AM – Blood pressure medicine, 1 PM – Vitamins after 
lunch.” 
So, This isn’t just “short-term remembering.” Contextual continuity can span across: 
● Multi-turn dialogues (within one session). 
● Sessions across days (long-term continuity). 
● Task-level memory (understanding that “vitamins after lunch” is a conditional event, not just a 
timestamp). 
This is how HealthMate feels like a companion, not a search engine. 
2. Personalization – Remembering You 
A generic AI feels robotic. A personal AI feels like your assistant because it adapts to you specifically. 
Memory is what allows that personalization. 
Lets say: 
HealthMate gradually learns: 
● You’re vegetarian. 
● You dislike strict tone and prefer gentle encouragement. 
● You usually exercise in the evening, not morning. 
● You’re managing diabetes, so sugar intake is important. 
Now, compare: 
Without memory: 
● Suggests: “Try this chicken protein bowl for dinner.” 
● Tone: “You must complete 30 minutes of running daily.” 
● Output: Feels irrelevant, bossy, frustrating. 
With memory: 
● Suggests: “Here’s a quick high-protein vegetarian paneer stir fry.” 
● Tone: “You did great yesterday! How about another light walk this evening?” 
● Output: Feels tailored, motivating, and caring. 
So, Personalization involves multiple layers of memory: 
1. Profile Memory – Static facts (age, weight, dietary restrictions). 
2. Preference Memory – Dynamic likes/dislikes (workout style, food habits). 
3. Behavioral Memory – Patterns over time (evening workouts, morning hydration). 
4. Tone Memory – Interaction style (encouraging vs. formal). 
This is how HealthMate becomes unique for each person, not a “one-size-fits-all” chatbot. 
3. Learning and Adaptation – Growing Smarter Over Time 
Humans improve by learning from experience. Without memory, AI would repeat the same mistakes 
forever. With memory, the AI can improve like a real assistant. 
Let say: 
● Week 1: You say, “I want all my meals under 500 calories.” 
● Week 2: The AI mistakenly suggests a 650-calorie recipe. You correct it. 
● Week 3: The AI never repeats that mistake. It now filters recipes automatically. 
Without memory: The AI would forget the correction, making the same error again. 
With memory: The AI adapts and even proactively adjusts, saying: 
● “Here are three recipes under 500 calories. I avoided high-sugar options because of your diabetes 
profile.” 
So, Adaptation is about different types of learning through memory: 
● Error Correction Memory → Learns from mistakes. 
● Constraint Memory → Remembers rules (calories < 500, vegetarian only). 
● Optimization Memory → Learns efficiency (if you skip workouts on weekends, it avoids 
scheduling them then). 
This is how HealthMate becomes better over time, almost like a coach that grows with you 
Memory in AI agents is the key that unlocks true intelligence, allowing them to function like expert 
professionals — context-aware, proactive, and capable of handling complex multi-step tasks just like a 
human brain does. 
So far, we have seen how memory supercharges AI agents, enabling them to handle multi-step tasks, 
personalize interactions, and learn from feedback. Now, let’s take a step back and compare this with how 
traditional AI handled memory. 
This comparison is important because it shows us the evolution — how we moved from static systems to 
dynamic, adaptive, agentic intelligence. 
1. Traditional AI Memory: Pre-Programmed Knowledge Bases 
In the early days, AI systems relied on static, pre-programmed knowledge bases. These were like large 
databases or sets of rules that humans had to manually feed into the system. 
The key thing here is: this memory was fixed. If you wanted to update information, a developer or 
domain expert had to change the database. 
This meant that traditional AI could perform well in narrow, predefined tasks, but it struggled in 
dynamic environments."* 
● Example: 
○ A classical travel booking system could show you flight schedules and hotel listings, but 
it could not remember that you always prefer aisle seats, vegetarian meals, or boutique 
hotels. Every session was a fresh start. 
Now that we’ve seen how traditional AI handled memory through static, pre-programmed knowledge 
bases, it’s clear why those systems felt limited — they could only operate within the box we designed for 
them. 
But the world isn’t static. User needs change, data keeps evolving, and decisions often require learning 
from past experiences. This is where modern, agentic AI comes in. Instead of being locked in fixed 
databases, these agents use memory that is adaptive, evolving, and dynamic, much closer to how 
humans remember, learn, and apply knowledge in real-time. 
So let’s explore how agentic AI memory works, and why it marks such a big leap forward from 
traditional systems. 
2. Agentic AI Memory:  
Now, let’s contrast that with agentic AI systems powered by LLMs. 
Here, memory is not just a static database — it’s evolving, adaptive, and dynamic. These systems 
combine long-term storage with the ability to retrieve knowledge at the right time, and they learn 
continuously from interactions. 
This makes the agent more context-aware, personalized, and proactive. 
1. Context-Aware 
For example: A modern travel AI agent not only remembers your last trip to London but also recalls that 
you chose a window seat, preferred Hilton hotels, and declined travel insurance. On your next trip, it 
proactively suggests flights with window seats, recommends Hilton properties, and asks if you’d like to 
reconsider insurance — all while pulling in the latest flight availability and hotel deals dynamically. 
The ability of the agent to retain and use information from previous interactions to make sense of the 
current request. 
● Example: 
If you said “Book me a hotel near the Eiffel Tower” after asking for a flight to Paris, a 
context-aware agent knows that the hotel booking is connected to your Paris trip — you don’t 
have to repeat “Paris” again. 
2. Personalized 
The ability to adapt decisions and responses based on a user’s unique history, preferences, and behavior. 
● Example: 
If you always pick aisle seats and 4-star hotels, the agent remembers this and automatically 
prioritizes those options for your future trips without asking you every time. 
3. Proactive 
The ability of the agent to anticipate needs and take action before being explicitly asked, using 
memory and reasoning. 
● Example: 
If you often travel for conferences in March, the agent may proactively remind you: “Flights to 
Berlin for next March are available now at discounted rates. Would you like me to check hotels 
too? 
But this raises an important question: How do these agents actually remember all this information? Where 
is this memory stored, and how is it recalled at the right moment?" 
To answer that, let’s look under the hood. Just like the human brain stores memories in different regions, 
AI agents store their memories in specialized databases. But unlike humans, these memories aren’t just 
raw text — they’re converted into vector embeddings that make them searchable and meaningful. 
Two Common Techniques of Memory Storage 
In modern AI agents, there are two major approaches to storing memory:" 
1. Vector Database Storage 
2. Knowledge Graph Storage 
This is very similar to what we saw in the RAG module, where documents were stored in vector databases 
for retrieval. The difference here is that instead of storing research papers or knowledge bases, we’re 
storing interaction histories, user preferences, and contextual details that shape the agent’s behavior 
1. Vector Database Storage 
A vector database stores information as high-dimensional numerical embeddings. These embeddings 
capture the meaning of text or interactions, making it possible to search by semantic similarity rather 
than just keywords. 
● Why useful for agents: The agent can quickly retrieve relevant past experiences or user 
preferences by comparing embeddings. 
● Example: 
○ Statement: “I prefer vegetarian meals.” → converted into an embedding → stored in a 
vector DB. 
○ Later request: “Book me a flight to New York.” → the agent retrieves the preference 
embedding and automatically adds a vegetarian meal. 
2. Knowledge Graph Storage: 
A knowledge graph is a way of storing information where: 
● Entities (things like a person, a hotel, or a city) are represented as nodes. 
● Relationships (connections like "lives in", "prefers", "is located in") are represented as edges that 
link those nodes together. 
So instead of just keeping facts as separate sentences, the knowledge graph links them into a network of 
connected knowledge. 
Think of a knowledge graph like a mind map: 
● Imagine you’re planning a trip and you draw circles for “Me”, “Hilton Hotels”, “London”, and 
“Flights”. 
● Then you draw lines: 
○ I prefer Hilton 
○ Hilton is in London 
○ London has airports with flights from New York 
Why Useful for Agents 
When you later think: “I need a hotel in London”, you don’t start from scratch — your mind map already 
tells you: Oh, I like Hilton, and Hilton has a hotel in London — that’s a great option. 
This is exactly what a knowledge graph gives to an AI agent: a mental map of how everything connects, 
instead of scattered, disconnected notes 
For an AI agent, this means memory isn’t just about recalling a single fact — it’s about reasoning over 
how facts are connected. 
● Traditional memory → isolated pieces of information. 
● Knowledge graph memory → a web of interconnected knowledge that allows the agent to infer 
new insights. 
Example: 
Let’s break it down step by step: 
1. Fact 1: “User prefers Hilton hotels” → stored as a node User connected to a node Hilton by the 
edge prefers. 
2. Fact 2: “Hilton is in London” → stored as a node Hilton connected to a node London by the edge 
located in. 
When the user says: “Book me a hotel in London” — 
● A system with no knowledge graph just searches hotels in London, ignoring your preferences. 
● A system with a knowledge graph follows the connections: 
○ User → prefers → Hilton → located in → London. 
○ So it recommends Hilton London first, because it understands the relationship between 
your preference and the location. 
So now we know where memory lives in AI agents — either in vector databases or in knowledge graphs. 
But memory isn’t just about storage; it’s also about how it is organized, retrieved, and used during 
interactions. 
Just like the human brain has different kinds of memory — short-term memory for immediate tasks, 
long-term memory for life experiences, and working memory for reasoning — AI agents also rely on 
different types of memory to function effectively. 
Let’s now explore the different types of memory in AI agents and see how each one plays a critical role 
in making them smarter and more human-like. 
Memory in AI Agents: 
So, an AI agent is more than a chatbot or a model spitting out text. It i
goal-directed system that can: 
1. Perceive its environment, 
2. Reason and plan about what to do next, 
3. Act on the world through tools or interfaces, 
4. Learn from feedback, and 
5. Crucially, remember past experiences to improve future decisions. 
You can think of it as a closed feedback loop rather than a one-shot predictor: 
Perceive → Remember/Recall → Think/Plan → Act (with tools) → Observe outcome → Update 
memory → (repeat) 
This loop is what makes agents feel alive and adaptive, instead of just reactive. 
s a 
Now, imagine you are a personal librarian for someone named Alex. Your job isn’t just to hand books 
when Alex asks. You are also expected to understand Alex’s reading habits, preferences, and goals 
over months and years. 
● On Monday, Alex says, “I like mystery novels.” You remember this. 
● On Wednesday, Alex asks: “Can you recommend a good book for me?” You don’t just pick a 
random book — you choose a mystery novel because you remember his preference. 
● Next month, Alex says, “I want to read something different.” You remember what he has already 
read in the past, so you suggest a thriller instead of repeating books he’s already read. 
If you didn’t remember anything, you’d have to ask every single detail from scratch: “Do you like 
mystery or romance today?” This is inefficient and feels unnatural. 
Humans remember facts, preferences, events, and outcomes because memory lets us contextualize the 
present with the past. Without it, every interaction is isolated, shallow, and reactive. 
Most vanilla LLMs are like assistants with no memory: 
● They are reactive. Reacting means they only respond to the information you provide in the 
current session. 
● They cannot recall past interactions unless you feed the previous conversation again. 
For example: 
User: “Remind me what I scheduled yesterday.” 
AI without memory: “I don’t know. Can you tell me?” 
Clearly, that is not very helpful. 
Now imagine if the AI could store, categorize, and recall information intelligently: 
● Store: Keep track of past interactions, decisions, or relevant facts. 
● Categorize: Organize memory into tasks, preferences, or context (e.g., meetings, hobbies, favorite 
foods). 
● Recall: Use this memory proactively to provide context-aware recommendations. 
Think about your own brain for a second: 
● You can remember a phone number for a few seconds, 
● You can recall what you did on your last birthday, 
● You also know that Paris is the capital of France, 
● And you never forget how to ride a bike. 
Clearly, these are different kinds of memory serving different purposes. 
In the same way, LLM-based AI agents also rely on different “types” of memory. Some are short-term 
(just for the current chat), some are long-term (persist across sessions), and some are more like skills or 
facts. 
Now, let’s break down the 5 major types of memory 
Types of Memory: 
Before diving into all the details, it’s helpful to first see the big picture. 
Just like in humans, memory in LLM-based AI agents can broadly be thought of in two main types: 
Then, inside Long-term Memory, we can further break it down into: 
1. Short-term (Working) Memory – 
This is like a scratchpad. It only holds information for a short duration just enough to complete 
the current task or conversation. 
2. Long-term Memory – 
This is like a library. It stores information for reuse later — even after the current conversation 
ends. 
● Episodic Memory → personal experiences or specific events. 
● Semantic Memory → facts, knowledge, concepts. 
● Procedural Memory → skills or “how-to” steps. 
So, first we’ll understand Short-term vs Long-term as the foundation, and then we’ll zoom in to explore 
the flavors of long-term memory. 
1. Short-term Memory in Action 
Imagine you’re chatting with an AI Customer Support Agent about your new headphones. 
You type: 
“My left earbud isn’t connecting to Bluetooth.” 
● In the next message, you ask: 
The AI agent immediately needs to keep this detail in mind — “left earbud issue” — so it can 
troubleshoot step by step. 
“What should I try first?” 
The AI should still remember that it’s the left earbud that has the problem — otherwise, its advice won’t 
make sense. 
But here’s the catch: if you come back tomorrow and start a fresh chat, the agent may no longer remember 
today’s problem. Why? Because this detail was only stored in short-term memory, not in its long-term 
store. 
Short-term memory in LLM-based AI agents is the temporary context window — a limited 
“scratchpad” that holds only the most recent information from the conversation. 
● It’s volatile → only lasts during the current session or until the context window overflows. 
● It’s fast → the agent can instantly use it to make sense of the ongoing conversation. 
● It’s limited → if too much text piles up, older parts “fall out” (get forgotten). 
Human Analogy: 
It’s like remembering a phone number long enough to dial it, but forgetting it 10 minutes later. 
Why it matters in AI agents: 
● If the short-term memory is too small → the agent “forgets” earlier parts of the chat. 
● If it’s too big → processing slows down, and costs go up. 
Now that we understand what short-term memory is — basically the agent’s “scratchpad” — the next big 
question is: 
How much can this scratchpad actually hold? 
This is where the concept of context window size comes in. 
Just like your own brain has a limit — you can maybe remember a 7-digit number easily, but struggle 
with 20 digits — AI models also have a limit on how much conversation history they can actively keep in 
memory at once. 
1.1 Context Window Size in Short-term Memory 
In LLM-based agents, the context window is the upper bound of short-term memory. It directly 
controls how much of the conversation history the model can “see” at one time. 
Short-term memory isn’t just about remembering recent text — it’s about deciding what fits inside the 
window and what gets cut off. 
If the window is small, the agent risks dropping critical context too early. 
If the window is large, the agent can hold more — but at the cost of slower processing and higher 
compute. 
Think of context window like working memory bandwidth: 
● You might be able to keep 5–7 things in mind at once, but once someone keeps talking, earlier 
items fall off. 
● A bigger mental “scratchpad” doesn’t always help — sometimes you just end up with too much 
noise and can’t focus on the relevant details. 
Why It Matters Beyond the Basics: 
1. Context Overflow Isn’t Always Obvious 
○ Users often assume the AI “remembers everything” in a chat. 
○ In reality, if the conversation exceeds the token limit, the earliest parts vanish silently. 
○ Example: In a 4K-token window, if your first 500 tokens describe user preferences, but 
after a long dialogue those tokens get pushed out, the AI will completely forget them — 
it’s not that it’s ignoring them; they’re literally invisible. 
2. Memory Compression vs. Raw History 
○ To fight this, many systems summarize old text and reinsert the summary into the 
context. 
○ But this comes with trade-offs: summaries compress meaning, and details can be lost. 
○ Example: “User allergic to peanuts” might get summarized as “User has food allergies,” 
which changes the meaning. 
3. Window Size ≠ Useful Memory 
○ A bigger context window doesn’t always mean better. 
○ Large windows increase irrelevant recall: the model may pull in unnecessary details just 
because they’re still visible. 
4. Real-world Practices 
○ This sometimes leads to “contextual distraction,” where the AI mixes in old irrelevant 
info. 
○ Example: A support bot with 128k context might still surface a 2-month-old device issue 
when the user is now asking about billing. 
○ ChatGPT/Gemini: Users think the bot “remembers” them, but most of the time it’s just 
the context window + session history. 
○ Claude 2/3 (Anthropic): Marketed its 100k+ token window, but Anthropic admitted that 
too-large windows caused higher hallucination risk, since the model struggled to 
prioritize what matters. 
○ LangChain Agents: Often combine retrieval with short-term context, because relying on 
raw context window is brittle. 
So the context window defines how much short-term memory an agent can juggle. But what happens 
when this window gets full? That’s where the idea of forgetting by overflow comes into play. 
1.2 Forgetting Mechanism (Overflow) in Short-term Memory 
In LLMs, forgetting isn’t like human memory decay (slow fading). Instead, it’s structural and sudden: 
once the conversation exceeds the context window limit, the oldest tokens are chopped off. 
This is called overflow forgetting. 
Imagine your brain as a whiteboard: 
● You’re writing down notes as someone speaks. 
● When the whiteboard fills, you erase from the top and keep writing at the bottom. 
● Whatever was erased is gone — you can’t recall it anymore. 
That’s exactly how overflow forgetting works in LLM short-term memory. 
Key Characteristics 
1. Hard Cutoff, Not Gradual Loss 
○ In humans, we “kind of” remember fuzzy details from the past. 
○ In LLMs, it’s binary: either the token is inside the window (100% visible) or outside (0% 
visible). 
○ Once it’s gone, the model has no access at all. 
Example: You tell your AI tutor 20 messages ago that you’re weak in calculus. Once that part is 
pushed out of the window, the AI will stop tailoring lessons accordingly — as if you never said it. 
2. Overflow is Invisible to the User 
○ The model doesn’t warn: “I forgot earlier context.” 
3. Risk of Broken Coherence 
○ Users believe it’s still there, but the agent is now operating with incomplete info. 
○ This causes frustration when the AI suddenly “acts dumb” or repeats old advice. 
○ If critical grounding facts (like allergies, job preferences, or system settings) overflow, 
the AI may give unsafe or irrelevant answers. 
○ Healthcare example: If a patient’s “allergic to penicillin” note gets dropped, the AI might 
recommend penicillin again later. 
4. Mitigation via Summarization or External Memory 
○ Many frameworks (LangChain, LlamaIndex, RAG pipelines) intercept overflow by 
summarizing older context or storing it in a vector DB for retrieval later. 
○ But summarization introduces distortion (over-generalization), and retrieval isn’t always 
guaranteed. 
Real-world Example 
● ChatGPT (free-tier, GPT-3.5 era): Had ~4K tokens. After ~15–20 messages, earlier parts of the 
chat would disappear silently. Users thought it was “forgetful,” but technically it was just 
overflow. 
● Customer Support Bots: In telecom or banking, after long troubleshooting, earlier parts of the 
conversation fall out. That’s why many bots ask you to “restate” your problem if the chat drags 
on. 
“So overflow forgetting shows us that short-term memory is fragile — too small, and we lose critical 
details. Too big, and we risk distraction and cost. This brings us to the trade-offs of short-term memory: 
how big should it be, and what’s the price we pay either way?” 
1.3 Trade-offs of Short-term Memory in LLM Agents 
Short-term memory (the context window) is like a scratchpad: bigger isn’t always better, and smaller 
isn’t always worse. Let’s look at the trade-offs. 
1. Small Context Window 
Advantages: 
Drawbacks: 
● Cheaper & faster: Fewer tokens processed per request → lower inference cost and latency. 
● Lower noise: The agent focuses only on the most recent, relevant details instead of sifting 
through a mountain of past text. 
● Easier debugging: Developers know exactly what’s inside the model’s “attention span.” 
● Frequent forgetting: Older but still-relevant details vanish quickly. 
● User frustration: “Why do I have to repeat myself?” 
● Context resets: Breaks coherence in longer tasks (e.g., tutoring, therapy, complex 
troubleshooting). 
Example: 
A banking chatbot with a 2K context window might forget the customer’s account type halfway through 
a 20-message session, forcing the user to re-identify themselves repeatedly. 
2. Large Context Window (Wide Scratchpad) 
Advantages: 
● Longer coherence: Keeps entire conversations visible without summarization. 
● Better grounding: Reduces chance of dropping critical details. 
● More natural UX: Feels like the AI truly “remembers” the conversation. 
Drawbacks: 
● Higher cost: Every token (even repeated greetings or small talk) adds to compute cost. 
● Slower responses: Processing 100K tokens takes much more time than 2K. 
● Noise dilution: More irrelevant details can confuse the model (LLMs don’t inherently know 
what’s important). 
Example: 
Anthropic’s Claude 2 (100K context) can handle entire books in memory. But feeding 200 pages of raw 
logs into a support agent doesn’t guarantee better answers — the model may still latch onto irrelevant 
sentences buried inside 
Think of it like carrying a backpack: 
● A small backpack (tiny window) is light and easy but forces you to leave behind useful tools. 
● A huge backpack (giant window) fits everything but slows you down and buries what you 
actually need. 
● Smart travelers pack only essentials and keep the rest in checked luggage (hybrid memory). 
So short-term memory size is a balancing act between cost, speed, and coherence. But even when the size 
is right, there’s another hidden challenge: how the model actually prioritizes and retrieves within that 
space. Let’s look at how forgetting and prioritization strategies shape short-term memory behavior. 
1.4 Forgetting & Prioritization in Short-term Memory: 
Short-term memory in LLM agents isn’t just about window size. 
Even within that space, the agent must choose which parts of the conversation remain “active”. 
Otherwise, the scratchpad gets cluttered with irrelevant details. 
1. The Eviction Problem: What Falls Out First? 
When the context window fills up, new tokens push old ones out. 
But the question is — which ones get evicted? 
● Naïve eviction (FIFO): Drop the oldest text. 
○  Simple, predictable. 
○  May discard still-relevant details. 
● Relevance-aware eviction: Use retrieval or scoring to keep “important” details in while 
discarding small talk. 
○ Retains useful context. 
○  Requires extra compute (summarization, scoring). 
Example: 
In a customer support chat, if you’ve been talking for 100 turns, the “hello” and “how’s your day?” lines 
should be dropped — not your actual account ID or troubleshooting steps. 
2. Summarization: Compressing Instead of Dropping 
Rather than forgetting completely, the agent can summarize old context before eviction. 
● Approach: Convert old dialogue into a short “gist” and keep that instead. 
● Saves space while preserving meaning. 
●  Summaries can distort or hallucinate if not carefully verified. 
Example: 
Therapy chatbot: Instead of storing every message from a 1-hour session, it might compress into: 
“User expressed ongoing stress about work deadlines, feels anxious about presentation.” 
3. Relevance & Importance Scoring 
● Recency: More recent details are more relevant. 
Example: 
AI Health Coach: 
LLM agents often use scoring systems to decide which parts of memory to keep in short-term: 
● Similarity: Compare embeddings of current query vs. past context. 
● Importance: Developer- or user-marked flags (e.g., “allergies” = critical). 
● Small talk (“nice weather today”) → low score → discarded. 
● “User has peanut allergy” → high importance flag → always retained or promoted into long-term 
memory. 
4. Forgetting is Not Always Bad 
Beginners often think “forgetting = bug.” 
But in practice, forgetting irrelevant details is essential: 
● Prevents noise from drowning out important facts. 
● Keeps costs manageable (tokens = money). 
 
● Improves clarity — the agent doesn’t keep repeating old stuff unnecessarily. 
 Real-world analogy: 
 When you study for exams, you don’t remember every sentence from every page. You filter → keep 
formulas, key concepts, and examples. That’s what short-term AI memory does too. 
1.5 Balance: Forgetting + Prioritization 
So, short-term memory works best when it: 
● Forgets irrelevant small talk (saves space). 
● Summarizes older context (keeps gist alive). 
● Prioritizes critical facts (never let go of allergies, IDs, preferences). 
This makes the agent feel coherent without bloating costs or hallucinating. 
 
 “We’ve now seen how short-term memory works: its size, and how it decides what to keep or drop. But 
short-term alone isn’t enough — real intelligence comes when the agent can remember across days, 
weeks, or even months. That’s where long-term memory comes in.” 
Now that we understand short-term memory — the AI’s scratchpad that holds recent conversation 
context — let’s think about its limitations. 
Short-term memory is fast, volatile, and session-bound: it helps the AI respond intelligently right now, 
but once the session ends or the context window fills up, all that information is gone. 
Imagine talking to a friend who forgets everything after the conversation ends — every chat feels like the 
first time, no matter how many times you’ve interacted before. 
This is where long-term memory comes in. Unlike short-term memory, long-term memory is persistent: 
it allows AI agents to remember your preferences, past interactions, and learned patterns across 
sessions. 
In other words, if short-term memory is the scratchpad, long-term memory is the agent’s personal 
notebook, diary, and knowledge library all rolled into one. 
So next, we’ll explore how long-term memory works, why it matters, and the different types that 
make AI agents truly personalized and intelligent. 
2. Long-term Memory 
2.1 How Long-Term Memory Works in AI Agents 
Long-term memory in AI isn’t magic — it’s a system of storage, retrieval, and integration 
mechanisms that lets an agent remember, reason, and act over multiple sessions. Think of it as a 
super-smart database tailored for human-like recall. 
Think of memory in an LLM agent as a smart filing system the agent uses all the time. You want that 
system to capture the right things, store them safely, find them quickly, use them correctly, update them 
when things change, and delete them when needed. Below I walk through each operation in depth — plain 
language, concrete examples, pitfalls, and practical checklists you can use as a starter implementation 
plan. 
Here’s the step-by-step process: 
User speaks → Generate a memory item → Store it (vector + metadata) → Later Retrieve it → 
Integrate into an answer → Update if facts change → Delete/Forget when required. 
1. Generating Memory — what to capture and how 
Simple idea: deciding what to write down. 
What happens 
When the user says something, the system decides: 
● Is this worth saving? 
● If yes, how to represent it (raw text, short summary, or a structured field)? 
How it’s done: 
Beginner example 
● Extraction rules: a mix of keyword rules (e.g., “allergic”, “ssn”) and LLM-based extraction 
(summaries, structured fields). 
● Summarization: long chats are condensed into short summaries for long-term storage (e.g., 
“prefers remote work”). 
● Embedding: convert the text/summary into a numeric vector (embedding) for similarity search. 
User: “I’m allergic to peanuts and sesame.” 
Agent generates: 
● Raw note: "I am allergic to peanuts and sesame." 
● Structured fact: {allergies: ["peanuts","sesame"]} 
● Embedding for retrieval. 
Common pitfalls 
● Over-capture: saving every sentence → noisy DB. 
● Under-capture: saving only trivial bits → agent forgets important facts. 
● No provenance: storing facts without source makes them hard to validate later. 
Best practices 
● Use simple rules to detect high-value items (allergies, preferences, payment details). 
● Tag each memory with source, confidence, and timestamp. 
● Keep raw transcript in an archival store while storing a condensed semantic memory for retrieval. 
2 Storage — where and how you keep memories 
Simple idea: filing the note in the right folder so you can find it later. 
What it is 
● Text + embedding goes into a vector database (for semantic search). 
● Metadata (timestamp, tags, consent) goes into a relational or document DB. 
Key concepts (plain) 
● Embedding = fingerprint: a list of numbers that captures the meaning. 
● Vector DB: lets you find “similar meaning” items quickly (not exact word matches). 
● Metadata index: fast filters like user_id, date, tag. 
Storage choices & tradeoffs 
● Compression / quantization reduces cost but can slightly harm accuracy. 
● Namespace / sharding by user or tenant prevents accidental mixing. 
Pitfalls 
Starter checklist 
● Keep raw logs in cold storage (auditability) and condensed vectors in hot storage (fast retrieval). 
● Storing raw sensitive PII without redaction/encryption. 
● Putting all data in one big index (slower, risk of cross-tenant leaks). 
● Not storing provenance (where the memory came from). 
● Store: text, embedding, user_id, timestamp, consent, source_id. 
● Use per-tenant or per-user namespaces. 
● Encrypt data at rest and in transit. 
3 Retrieval — finding the right memories when needed 
Simple idea: searching your notes to answer the current question. 
How it works (simple flow) 
1. Pre-filter by metadata (user_id, topic) to narrow candidates. 
2. ANN / similarity search on embeddings to get top-k semantically similar memories. 
3. Re-rank candidates (optionally with a cross-encoder or rules). 
4. Return the best items to the LLM for integration. 
Important choices 
1. k (top-k) — how many memories to fetch. Small k may miss context; large k can confuse the 
model. 
Scoring — combine similarity, recency, and importance: 
score = 0.6*similarity + 0.3*recency_boost + 0.1*importance 
2.  
(tune weights as needed) 
3. Hybrid retrieval = metadata filter + ANN (fast + accurate). 
Example 
User asks: “Can I eat peanut butter?” 
● Filter by user_id. 
● ANN returns memory with embedding for “allergic to peanuts”. 
● Agent uses this memory to respond. 
Pitfalls 
● Returning old or irrelevant memories (forgetting). 
● Returning hallucinated facts saved earlier. 
● High latency on large indexes. 
Monitoring (what to watch) 
● Recall@k for known queries (did correct memory appear in returned set?) 
● Retrieval latency (p50/p95/p99) 
● User correction rate (how often users say “No, that’s wrong”) 
4) Integration — using memories when answering 
Simple idea: combine what you just retrieved with the current question so the answer is grounded in user 
facts. 
Two common integration patterns: 
Context-append: include retrieved memory snippets in the prompt for the LLM: 
[Memory]: "Allergic to peanuts" 
[User]: "Can I eat peanut butter?" 
[Agent]: <generate answer> 
● Template-driven response: use retrieved structured facts to fill a template (safer for high-risk 
domains). 
Things to watch: 
● Token budget — including too many long memories can exceed model limits. 
● Provenance display — show the user where the agent got a fact: “I’m recommending this 
because you told me on Aug 2. 
● Confidence handling — if memory has low confidence, the agent should hedge or ask a 
follow-up question. 
UX microflows: 
● If confidence < 0.6: ask “Do you still avoid peanuts?” before making a recommendation. 
● If memory conflicts with new input: resolve by asking or showing both facts for user to pick. 
Pitfalls 
5) Updating — keeping memories current 
Why updates are needed 
● Blindly using memories in critical domains (e.g., medical advice) without validation. 
● Exposing sensitive memory text in prompts to third-party APIs without redaction. 
Simple idea: edit or augment the note when facts change. 
People change: preferences, addresses, medical conditions. Memory must reflect that. 
Update strategies: 
● Append + version: keep earlier versions and write a new version (preferred for auditability). 
● Overwrite (with caution): replace a less important memory if it’s outdated. 
● Derived summary update: when several raw logs exist, regenerate a concise summary 
(consolidation). 
Example 
● Before: prefers coffee in morning (v1) 
● After: user says “I switched to tea” → create v2 with timestamp and mark v1 as superseded. 
Propagation 
If a memory is used to generate other derived summaries, on update you must recompute dependent 
summaries or mark them stale. 
Pitfalls 
● Not propagating updates to derived content → stale advice. 
● Overwriting raw logs (losing audit trail). 
Best practice 
● Use append-only raw logs + periodically refresh condensed summaries via scheduled 
consolidation jobs. 
6) Deleting / Forgetting — removing memory safely 
throw away or hide notes when asked or when they age out. 
Two forms 
When to delete 
● User requests deletion. 
Cascading deletes 
● Soft delete: mark memory deleted=true or invalid=true (keeps record but excludes from 
retrieval). 
● Hard delete: fully remove text and embeddings (needed for strict privacy laws). 
● Retention policy expired (e.g., auto-delete working context older than 30 days). 
● Memory identified as hallucination or erroneous. 
If you delete a base memory, ensure you invalidate or recompute any derived summary that used it. 
Pitfalls 
● Forgetting to remove the embedding (vector DB entry) — it may still be retrievable. 
● Incomplete deletion via soft delete only — auditors or attackers might still access raw logs. 
Memory Lifecycle in AI Agents — Summary Table: 
 
Stage Simple Idea 
(Beginner-Fri
endly) 
What Happens / 
How 
Best Practices Common Pitfalls 
1. Generating 
Memory 
Decide what’s 
worth writing 
down 
Extract facts via 
rules or LLM → 
Summarize long 
inputs → Create 
embeddings 
Save structured + raw 
text, add timestamp + 
provenance 
Over-capture 
(noise), 
under-capture 
(forgetting), no 
provenance 
2. Storage Filing notes in 
right folders 
Store text + 
embeddings in 
vector DB, 
metadata in DB 
Separate raw logs (cold) 
vs condensed vectors 
(hot), per-user 
namespaces, encryption 
Mixing tenants, 
storing raw PII 
unprotected, no 
provenance 
3. Retrieval Searching 
notes to 
answer 
question 
Metadata filter → 
ANN similarity 
search → Re-rank 
→ Return top-k 
Balance k, hybrid 
retrieval (filter + ANN), 
combine 
recency/importance 
Returning 
stale/irrelevant 
facts, high latency, 
hallucinated 
memories 
4. Integration Use past notes 
to ground 
answers 
Append retrieved 
snippets to prompt 
or fill structured 
templates 
Show provenance, 
manage token budget, 
confidence-based UX 
Overloading model 
context, exposing 
sensitive memory, 
blind trust 
5. Updating Keep notes 
fresh as facts 
change 
Append new 
version, mark old 
version 
superseded; 
regenerate 
summaries 
Append-only raw logs, 
periodic consolidation, 
track versions 
Overwriting raw 
logs, not 
propagating 
updates, stale 
summaries 
 
6. Deleting / 
Forgetting 
Throw away 
notes when 
asked or 
expired 
Soft delete (flag) 
or hard delete 
(remove from DB 
+ vectors) 
Respect user requests, 
cascading deletes for 
derived summaries 
Forgetting 
embeddings, 
incomplete soft 
delete, audit 
exposure 
we’ve looked at the full lifecycle of memory in AI agents — how it’s generated, stored, retrieved, 
integrated, updated, and eventually deleted. 
But here’s an important reality: in large-scale AI systems, we can’t keep everything forever. Memory is 
expensive — it takes up storage, slows down retrieval, and risks privacy issues if old or irrelevant data 
lingers. 
That’s where forgetting strategies come in. 
Instead of just blindly keeping or deleting data, advanced systems use smart forgetting methods. These 
strategies allow agents to remain efficient, respect privacy laws, and stay focused on what’s truly relevant. 
In the next section, we’ll explore the three main forgetting strategies used in large-scale AI apps — 
looking at when to forget, what to forget, and how to forget safely. 
2.2 Three Forgetting Strategies in Large-Scale AI Apps 
1. Periodical-based Deletion (Time-based forgetting) 
Think of this like your brain forgetting old stuff if you don’t use it often. 
● Each memory (a pair (q, e) = query and execution) has a count of how many times it was used. 
● If a memory was used a lot recently but not used anymore, its usage count will drop compared to 
before. 
● If the drop is big enough (below a threshold), we decide: "Okay, this memory isn’t that useful 
anymore, delete it." 
For Example: 
 It’s like cleaning your room every month — if you notice some clothes haven’t been worn in a while, you 
throw them out. 
This method only looks at recency and frequency, not usefulness. 
 A memory might be recent but still irrelevant, or old but still highly valuable. 
So, time alone can be a blunt tool. To refine our forgetting process, we need a way to judge not just when 
a memory was last used, but also how useful it actually was when we did use it. That brings us to 
history-based deletion.” 
2. History-based Deletion (Utility-based forgetting) 
This looks not only at how often you used a memory, but also at how useful it was. 
● A memory must be used at least n times before even considering deletion (so we don’t delete too 
early). 
● Then, we check its average usefulness over all past uses. 
● If the usefulness score is low, and it has been used enough times, we delete it. 
For Example: 
Imagine you have 10 apps on your phone. You use one app many times, but every time it feels useless 
(like an app that just crashes). Even though you opened it often, you’ll eventually uninstall it. 
This approach may keep some old but useful memories around forever, even if they’re never used again. 
That can bloat storage in large-scale apps. 
To strike the right balance, we need to combine the strengths of both methods — considering both time 
and usefulness. That’s where the combined approach comes in.” 
3. Combined Deletion (Best of both worlds) 
Here, we mix both ideas: 
● Check if it’s old/useless based on time and frequency (like method 1). 
● Also check if its average usefulness is low (like method 2). 
● Only delete if both conditions agree. 
For example: 
When cleaning your closet: 
● First, you see if you haven’t worn a shirt in a long time (time check). 
● Then, you think if the shirt was useful or stylish when you wore it (utility check). 
● If both answers are “No”, you throw it away. 
In real-world AI systems, forgetting isn’t just about saving space — it’s about keeping memory relevant, 
fresh, and safe. Each strategy has trade-offs, but the combined approach is often the most practical in 
large-scale deployments. 
Now that we understand what long-term memory means for AI agents — storing knowledge beyond a 
single interaction — the next question is: what exactly gets stored, and in what form? 
Just like in humans, not all memories are alike. 
● Some are about facts and knowledge of the world. 
● Some are about personal experiences we’ve gone through. 
● And some are about skills and actions we’ve learned to perform. 
In cognitive science, and by extension in AI memory design, these are called the three types of 
long-term memory: semantic memory, episodic memory, and procedural memory. 
Let’s look at each of these in turn, and see how they shape the way an AI agent ‘remembers’ and acts. 
2.3 Types of long-term memory: 
Just like humans, AI agents need long-term memory — a way to store knowledge, experiences, and skills 
beyond the current conversation. But not all memories are the same. In cognitive science and AI design, 
long-term memory is often divided into three categories: semantic, episodic, and procedural memory. 
Each plays a different role in how an agent understands, recalls, and acts.” 
If we think about human memory, semantic memory is like your personal knowledge library — facts, 
concepts, meanings, and relationships that don’t depend on a specific event. For AI, it works the same 
way. Semantic memory helps an agent store and retrieve general knowledge — things it has learned 
across many interactions, not just one conversation. 
Let’s see how semantic memory shows up in AI agents, and why it’s so important. 
1. What is Semantic Memory in AI? 
1.1 How it Works: A Three-Stage Process 
1. Encoding 
Semantic memory in AI refers to a system's ability to store and access generalized factual knowledge 
about the world. Semantic memory is impersonal and objective, focused on concepts, facts, and 
relationships. It is the "mental encyclopedia" of an AI, allowing it to understand and reason about the 
world in a structured way. This type of memory is crucial for tasks like answering questions, 
comprehending language, and making logical deductions. 
The operation of semantic memory in AI can be broken down into three main stages: Encoding, Storage, 
and Retrieval. 
Encoding is the process of acquiring and structuring factual knowledge from various data sources. AI 
systems are trained on massive datasets, such as books, articles, and websites, to learn millions of facts 
and concepts. They identify entities (e.g., "Paris," "Eiffel Tower"), attributes (e.g., "is a city," "is a 
monument"), and relationships between them (e.g., "Paris is the capital of France"). This process 
transforms raw data into a structured format that the AI can understand and use. 
2. Storage 
Once encoded, this knowledge needs to be stored in a way that is organized and easily accessible. AI 
often uses a knowledge graph for this purpose. A knowledge graph is a network of interconnected facts, 
where entities are nodes and their relationships are edges. This structure allows the AI to store complex 
information and the relationships between concepts. . The knowledge is consolidated into this network, 
becoming a part of the AI's long-term memory, independent of the original training context. 
3. Retrieval 
Retrieval is the act of accessing stored facts to answer questions or perform reasoning. When a user asks 
a question, the AI's internal reasoning engine navigates the knowledge graph to find the relevant 
information. For example, if a user asks, "What's the capital of France?", the system follows the path from 
"France" to the relationship "has capital" and then to the entity "Paris." This process allows the AI to 
provide a direct and accurate factual answer without having to generate new information or rely on recent 
conversations 
2. Episodic memory: 
Episodic memory is a type of long-term memory that allows us to recall and mentally re-experience 
specific events from our personal past. In simple terms, it is the “memory of experiences” — the what, 
where, and when of our lives. For example, remembering the time you celebrated your last birthday, the 
place you visited on vacation, or the conversation you had with a friend yesterday are all uses of episodic 
memory. 
2.1 The Stages of Episodic Memory 
This concept was first introduced by psychologist Endel Tulving, who distinguished episodic memory 
from semantic memory (facts and general knowledge) and procedural memory (skills and habits). 
Unlike semantic memory, which tells us that Paris is the capital of France, episodic memory lets us recall 
the trip we personally took to Paris, the sights we saw, and the emotions we felt. 
1. Encoding – Capturing the Experience 
Encoding is the process of transforming raw experiences into memory. In humans, this involves 
combining sensory inputs (sights, sounds, smells), emotions, and contextual details into a 
structured representation. For example: 
○ Remembering the first time you tried a new dish at a restaurant, along with the taste, the 
ambiance, and the friends you were with. 
AI Example: A virtual personal assistant could encode your previous requests, such as 
remembering you prefer “morning coffee reminders” or the route you usually take to work. This 
allows the AI to anticipate your needs and provide better, context-aware assistance. 
2. Storage (Consolidation) – Making it Last 
Once an experience is encoded, it needs to be stored for long-term use. In humans, this involves 
consolidating the memory from the hippocampus to the neocortex. Memories aren’t fixed; they 
can be updated or reinforced over time. 
○ Example: You might recall a vacation to Paris differently years later, adding details you 
learned from photos or stories shared by friends. 
AI Example: AI-powered learning platforms can “consolidate” user interactions to improve 
recommendations. For instance, a fitness app could remember which exercises you prefer, adjust 
difficulty levels over time, and even note the context (home vs. gym). 
3. Retrieval – Recalling and Using Memories 
Retrieval is the act of recalling stored memories when they are needed. In humans, a cue or 
context triggers the hippocampus to reactivate the relevant memory network. 
○ Example: Smelling fresh bread might remind you of your grandmother’s kitchen and the 
weekends you spent baking together. 
○ Example: Recalling the layout of a new city you visited last year to navigate more 
efficiently today. 
AI Example: Conversational AI with episodic memory could recall past interactions with a user. 
For example: 
2.2 Uses of Episodic Memory in AI Systems 
1. Planning 
○ A customer service chatbot remembering a user’s previous complaint and resolving it 
faster. 
○ An educational AI tutor recalling that a student struggled with fractions last week and 
tailoring the next lesson accordingly. 
Episodic memory is a powerful cognitive mechanism that extends beyond simply storing past events. In 
AI, implementing episodic-like memory allows systems to plan, predict, problem-solve, make 
decisions, and learn from experience in a way that is context-aware, adaptive, and personalized. 
Research in neuroscience and cognitive science shows that episodic memory relies on interconnected 
brain systems, and this complexity provides rich inspiration for designing AI with memory capabilities. 
Episodic memory enables AI systems to anticipate future events by leveraging past experiences as 
“building blocks.” Memories of prior interactions or sequences of events can be recombined to handle 
novel scenarios. 
Mechanism: 
● Past episodic records act as templates or reference points. 
● AI can simulate alternative sequences of actions based on prior outcomes. 
AI Applications: 
● Virtual assistants remembering user schedules and suggesting optimized task sequences. 
● Autonomous navigation systems recalling past route efficiencies to plan new trips. 
● Supply chain AI predicting inventory needs by recalling seasonal trends and past demand 
patterns. 
2. Imagination and Prediction 
Episodic memory allows AI to generate hypothetical scenarios by extrapolating from past experiences. 
This predictive ability improves proactive decision-making. 
Mechanism: 
● Episodic memory stores contextualized experiences, including sequences and outcomes. 
● AI systems can activate similar episodes to simulate future states or estimate outcomes. 
AI Applications: 
● AI-driven marketing platforms predicting user preferences based on past interactions. 
● Healthcare AI anticipating patient follow-ups or potential complications by recalling similar 
cases. 
● Smart home systems predicting energy consumption patterns or environmental needs. 
3. Problem Solving 
Mechanism: 
● Memory retrieval provides relevant contextual data. 
AI Applications: 
Episodic memory supports flexible, context-sensitive reasoning. AI can solve new problems by adapting 
solutions that worked in similar past episodes. 
● AI can combine components from multiple past experiences to generate novel solutions. 
● Troubleshooting AI that references past technical support tickets to resolve current issues. 
● Robotics systems recalling prior assembly sequences to adapt to new configurations. 
● Industrial AI optimizing manufacturing processes based on historical production events. 
4. Decision Making 
Episodic memory allows AI to make informed decisions by evaluating previous outcomes, essentially 
learning from successes and failures. 
Mechanism: 
● Past episodes provide value estimations for possible actions. 
● AI can sample similar historical events to guide choice selection under uncertainty. 
AI Applications: 
● Recommendation engines recalling previous user preferences to suggest products or content. 
● Financial AI assessing investment strategies by referencing historical market episodes. 
● Game AI selecting strategies based on outcomes of prior matches or scenarios. 
5. Learning from Experience 
Episodic memory is “epistemically generative,” enabling AI to adaptively learn from past experiences 
and reinterpret them in light of new data. 
Mechanism: 
● Retrieval and reconsolidation allow AI to refine or update stored episodes. 
● Episodic records are not static; they can be enriched with new information to improve future 
performance. 
AI Applications: 
● Educational AI tracking student interactions and tailoring exercises based on prior errors. 
● Predictive maintenance AI learning from historical equipment failures to anticipate future 
breakdowns. 
● Conversational AI adapting dialogue strategies by analyzing patterns from past interactions. 
What is Procedural Memory in AI? 
Procedural memory in AI refers to the system’s ability to store and recall "how to do things"—that is, 
step-by-step methods, rules, or action sequences that help the agent perform tasks. 
Unlike semantic memory (which stores facts and knowledge) or episodic memory (which stores 
experiences and events), procedural memory is about skills, routines, and learned behaviors. It enables 
AI agents to repeatedly execute tasks efficiently without having to re-learn them each time. 
Think of it as the “muscle memory” of an AI agent. 
Key Characteristics 
1. Skill-Oriented – Focuses on how to do something rather than what something is. 
2. Implicit – Often stored in ways that don’t require conscious recall; the agent just "knows how." 
3. Reusable – Once learned, can be reused in multiple similar situations. 
4. Sequential – Typically involves step-by-step task execution. 
Examples in AI Agents 
● A robotic arm remembering how to pick up an object and place it. 
● A conversational AI recalling how to structure a polite response step by step. 
● A self-driving car remembering how to execute a lane change safely. 
● A trading bot remembering how to evaluate and place trades following a strategy. 
Phases of Procedural Memory in AI 
1. Acquisition (Learning Phase) 
Procedural memory can be thought of as having phases (similar to human skill learning): 
○ The agent learns a new procedure through training, reinforcement, or demonstration. 
○ Example: A reinforcement learning agent learns the sequence of moves to solve a maze. 
2. Consolidation (Optimization Phase) 
○ The agent refines the procedure, optimizing for speed, efficiency, or accuracy. 
○ Example: After many runs, the maze-solving agent learns shortcuts and reduces mistakes. 
3. Execution (Usage Phase) 
○ The agent retrieves and applies the stored procedure to perform tasks automatically. 
○ Example: The agent can now solve new mazes using the learned navigation pattern. 
4. Adaptation (Generalization Phase) 
○ The agent modifies or generalizes procedures to new but related tasks. 
○ Example: An agent trained to play one video game adapts its learned controls to a similar 
game. 
Comparison of Semantic, Episodic, and Procedural Memory in AI: 
Aspect 
Focus 
Analogy 
(Human) 
Semantic Memory 
Facts, concepts, general 
knowledge 
Episodic Memory 
Personal experiences & 
events 
General knowledge base Personal diary 
Data Stored Rules, definitions, 
relationships 
Retrieval 
Style 
Explicit (recall when 
needed) 
AI Example Collection of medical 
facts for a health agent 
Procedural Memory 
Skills, routines, “how-to” 
actions 
Muscle memory 
Contextual episodes with 
time & place 
Context-based (depends on 
situation) 
Remembering a specific 
past conversation with a 
user 
Use Case 
Reasoning, 
understanding, making 
inferences 
Personalization, adapting to 
history 
So far, we’ve seen why memory is so powerful in AI agents,. 
Step-by-step methods, 
learned behaviors 
Implicit (executed 
automatically) 
Remembering how to 
navigate a maze or execute a 
lane change 
Performing tasks efficiently 
& repeatedly 
But memory isn’t free. With all these benefits come serious challenges. 
● What should be remembered and what should be forgotten? 
● How do we store sensitive information safely? 
● How do we keep memory accurate, consistent, and scalable as the agent grows? 
These questions highlight that while memory makes agents smarter, it also introduces new risks and 
complexities. 
That brings us to our next topic: Challenges in Memory for AI Agents. 
5. Challenges in Memory for LLM-based AI Agents  
When we talk about “memory” in LLM agents, it isn’t like a human brain. It’s more like a well-organized 
filing cabinet. There are a few different drawers in this cabinet: 
1. Working context (short-term buffer): Whatever is in the current prompt window — like the 
most recent chat messages. 
2. Episodic memory: Raw transcripts of past interactions (like keeping a full diary of every 
conversation). 
3. Semantic / long-term memory: Summaries or compressed “embeddings” stored in a vector 
database. Think of it as “keyword-rich notes” that let the agent search quickly. 
4. Metadata / provenance: Labels and tags like timestamps, who said it, where it came from, and 
whether the user gave consent to store it 
Now let’s walk through the main challenges one by one. 
a. Forgetting vs Overfitting 
What really happens 
Problems show up because of both technology issues (how embeddings and retrieval work) and policy 
issues (how long we keep data, what we summarize, what we delete). 
● Forgetting: Because the agent’s memory retrieval system often prefers “recent” chats, older facts 
slowly disappear or get “summarized away.” It’s like stuffing a huge essay into a tweet — details 
get lost. 
● Overfitting: Sometimes the agent leans too heavily on a small piece of past information. It takes 
one thing you said and assumes it’s always true, even when things have changed. 
Why it matters 
LLMs don’t permanently know facts about you. They only know what’s in front of them + what they can 
retrieve. If retrieval is weak, they act clueless. If it’s too rigid, they act stubborn. 
Causes 
● Retrieval only pulling the top-N “similar” items, so older but important info never shows up. 
● Summaries that oversimplify and erase nuance. 
● No “freshness check” to give more weight to recent updates. 
Example: AI Career Counselor 
● Forgetting: The agent forgets that you said “I only want remote work” and keeps suggesting 
in-office jobs. 
● Overfitting: You once said you liked data science, so it always pushes data science jobs even 
after you move to product management. 
It’s like a friend who sometimes forgets your birthday (forgetting) but also never lets go of that 
embarrassing thing you said years ago (overfitting). 
How to fix it: 
● Use a layered memory: short-term context, long-term summaries, and raw transcripts. 
● Balance scores with a simple formula that considers similarity, recency, and importance. 
● Let the agent occasionally ask the user: “Hey, do you still prefer remote work?” 
But even if we fix forgetting and overfitting, there’s a scarier problem: what if the memory itself is 
wrong? 
b. Hallucination Amplification (when false memories take over) 
What really happens 
LLMs sometimes make things up (hallucinate). If those hallucinations get saved into memory, the agent 
will keep repeating them as if they’re facts. Over time, the “lie” spreads and becomes part of the agent’s 
personality. 
Example: Healthcare Assistant 
The agent once mistakenly records that a patient has “diabetes.” Now, every future recommendation — 
diet, exercise, reminders — is biased by this false memory. 
It’s like a photocopier copying a blurry page. Each copy looks worse, but no one realizes the original 
was already wrong. 
Fixes  
● Always store the source of information (provenance). The agent should know where a memory 
came from. 
● If something seems uncertain, flag it as low trust instead of storing it as fact. 
● Occasionally run “memory audits” — check old facts against the original data or ask the user to 
confirm. 
● Use version control: if a mistake is found, mark it invalid and roll back. 
Okay, so let’s say we’ve solved forgetting and hallucinations. The next challenge is not about accuracy 
but about safety. What if someone breaks into the memory box? 
c. Privacy & Security of Stored Interactions 
Why this matters for LLM agents 
LLM agents store chats, embeddings, and metadata. Even embeddings (the mathy vectors) can sometimes 
be reverse-engineered to recover private text. So memory isn’t just a harmless “index,” it can leak 
sensitive info. 
Example: Banking Chatbot 
If it stores full transcripts including card numbers or passwords without encryption, a database breach 
means huge financial risk. 
It’s like a hospital keeping patient files unlocked at the front desk. Even if doctors are honest, the lack 
of locks makes it unsafe. 
Fixes 
● Encrypt everything (at rest and in transit). 
● Use access controls — not every part of the system should see every memory. 
● Give users the ability to delete their history (“right to be forgotten”). 
● Log every memory access — who looked at what, when. 
But here’s the catch: these fixes work fine for one or two agents. What happens when you have 10,000 
agents all storing billions of memories? 
d. Scaling Memory for Thousands of Agents 
The problem 
Imagine trying to run a city-sized library instead of a single bookshelf. Suddenly, storage, speed, and 
organization all become huge problems. 
● Billions of embeddings = huge storage cost. 
● Retrieval must still be fast — no user will wait 10 seconds for an answer. 
● Agents must not “mix up” each other’s memories. 
Example: Customer Support at Scale 
A company has 10,000 AI agents, each handling different users. The system must store billions of past 
interactions, retrieve relevant context in under 1 second, and ensure user A’s data never leaks to user B. 
It’s like a massive hotel: 
● Each guest has their own keycard (private memory). 
● There’s also a shared cafeteria (shared knowledge base). 
● If the keys get mixed up, chaos erupts. 
Fixes : 
● Hot vs Cold storage: Keep recent stuff in fast storage, move old stuff into slower but cheaper 
storage. 
● Caching: Remember recent lookups so the agent doesn’t always query the big database. 
● Monitoring: Track speed, accuracy, and memory growth to avoid breakdowns. 
Challenge 
Forgetting vs 
Overfitting 
What Happens - Forgetting: older 
facts fade due to 
recency bias or 
summarization. - 
Overfitting: agent 
sticks too rigidly to 
a single past fact. 
Why it Matters 
Retrieval may be 
incomplete 
(forgetting) or too 
narrow 
(overfitting), 
leading to poor 
personalization. 
Example 
Fixes 
AI Career 
Counselor: • 
Forgets “I want 
remote work” → 
suggests office 
jobs. • Overfits 
“likes data 
science” → 
keeps pushing 
data science 
roles. - Layered memory 
(short-term, 
summaries, raw 
logs). - Balance 
similarity, recency, 
importance in 
retrieval scoring. - 
Occasionally 
confirm with the user 
(“Do you still prefer 
remote work?”). 
 
Hallucination 
Amplification 
LLM hallucinations 
get stored as 
“facts,” then 
repeated and 
reinforced. 
False info can 
spread through the 
agent’s personality 
or reasoning, 
compounding 
errors. 
Healthcare 
Assistant: 
wrongly records 
“diabetes” → all 
future advice is 
biased. - Store provenance 
(source of memory). - Flag low-trust info 
instead of saving as 
fact. - Memory 
audits & user 
confirmations. - 
Version control: 
rollback when errors 
found. 
Privacy & 
Security 
Stored chats, 
embeddings, and 
metadata can leak 
sensitive info if 
breached. Even 
embeddings can 
sometimes be 
reverse-engineered. 
Risks legal, 
financial, and trust 
issues. 
Banking 
Chatbot: stores 
card numbers 
without 
encryption → 
massive risk in a 
breach. - Encrypt memory at 
rest & in transit. - 
Strict access 
controls. - User 
deletion rights 
(“right to be 
forgotten”). - Audit 
logs for memory 
access. 
Scaling 
Memory 
Billions of 
embeddings across 
thousands of agents 
→ huge storage, 
retrieval latency, 
and cross-tenant 
risks. 
At scale, memory 
must stay fast, 
cheap, and isolated 
per user/agent. 
Customer 
Support at Scale: 
10,000 AI 
agents, billions 
of interactions 
→ must retrieve 
in <1s without 
mixing user 
data. - Hot vs Cold 
storage. - Caching 
frequent lookups. - 
Per-user namespaces 
to prevent leaks. - 
Monitor speed, 
accuracy, and 
growth. 
 
Conclusion: 
● Memory transforms AI agents from reactive responders into intelligent, adaptive systems that can 
recall, learn, and personalize. 
● Traditional AI relied on static, pre-programmed memory, while modern agentic AI uses dynamic 
and evolving memory for real-world adaptability. 
● Different types of memory (short-term, long-term, episodic, semantic, procedural) each play a 
unique role in enabling human-like intelligence. 
● Techniques like vector databases and knowledge graphs make storage and retrieval efficient, but 
they come with trade-offs. 
● Building memory-enabled agents requires balancing opportunities with challenges such as 
forgetting, hallucinations, privacy, and scalability. 