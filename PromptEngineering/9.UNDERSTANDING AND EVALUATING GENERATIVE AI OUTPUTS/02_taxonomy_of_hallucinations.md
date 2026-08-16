# Module 2: Taxonomy of Hallucinations

Not all hallucinations are created equal. Sometimes, the AI simply makes up a fact; other times, it invents a source, or even changes the structure of the output. If we treat all hallucinations as the same kind of error, we will never know how to fix the underlying problem.

By using a **taxonomy**—a simple classification system—we can label, discuss, and tackle each type of hallucination with the right mitigation strategy:

* **Different Root Causes**: A hallucination caused by missing training data requires different fixes (e.g., Retrieval-Augmented Generation) compared to one caused by poor prompt structure (which requires better schema instructions or system prompt constraints).
* **Different Detection Strategies**: Catching a fake academic citation requires cross-referencing databases, whereas spotting vague, misleading language requires logical checks or human rubrics.
* **Better Debugging**: If we identify an error as a *structural hallucination*, we know we need validation tools (like Pydantic or JSON schema). If it is a *factual hallucination*, we need grounding.

---

## 1. Factual Fabrication

**Factual fabrication** occurs when an AI model creates facts, names, statistics, or historical events that do not exist in reality, presenting them with high confidence as if they were true. 

### A Real-World Incident
In 2023, a lawyer in the United States used ChatGPT to prepare a legal filing. ChatGPT confidently provided legal case citations and summaries to support the lawyer's argument. However, when the judge and opposing counsel went to verify the citations, they discovered that **none of those legal cases existed**. 

ChatGPT had fabricated the cases, complete with fake citation numbers and judicial opinions. The lawyer faced significant court sanctions and public embarrassment for trusting the AI's output without verification. This landmark event showed the professional world why blind trust in AI outputs is extremely risky.

### Why It Happens
* **No Database of Truth**: LLMs do not store a database of facts. They are trained to predict the next word in a sequence based on statistical patterns.
* **Pattern Stitching**: If the model has incomplete knowledge on a topic, it will "fill in the blanks" using style and word combinations that sound correct and authoritative.
* **Lack of Grounding**: Without integration with external tools (like search engines or internal databases), the model must rely entirely on its static training weights, leading to guesses when queries exceed its training limits.

---

## 2. Citation Hallucination

**Citation hallucination** is a specific type of fabrication where the model generates references to articles, books, academic journals, or authors that sound incredibly realistic but are entirely fictional.

### A Real-World Incident
In 2023, researchers and professors noticed that when they asked ChatGPT for papers on niche academic topics, the AI would return highly professional references:

```text
Smith, J. & Wong, L. (2019). Advances in AI Security. Journal of Emerging Technologies, 34(2), 112–130.
```

When they looked for these papers, they found:
* The authors did not exist, or had never written such a paper together.
* The journal was real, but the specific volume, issue, and title were completely made up.
* The DOI (Digital Object Identifier) link provided was dead or belonged to a different paper.

This led to academic institutions issuing urgent advisories, plagiarism detection tools upgrading their algorithms to look for fake citations, and faculty discouraging students from copying references directly from LLMs.

### Why It Happens
* **Structural Familiarity**: The model knows what an APA, MLA, or Harvard style citation looks like (author names, years, italicized journals, page ranges).
* **Probability Matching**: It generates synthetic citations by pairing realistic-sounding terms and names based on style patterns seen in its training data, rather than retrieving active entries from a live index.
* **No Validation Checks**: Standard language models do not verify if a generated URL or DOI actually points to a live document.
