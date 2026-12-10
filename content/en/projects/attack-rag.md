Title: attack-rag: question answering over MITRE ATT&CK, measured
URL: projects/attack-rag/
Save_as: projects/attack-rag/index.html
Summary: A RAG assistant that answers security questions from MITRE ATT&CK with citations, and the evaluation that shows how well it works.

**Code:** [github.com/OrestisManonas/attack-rag](https://github.com/OrestisManonas/attack-rag) ·
**Stack:** Python, sentence-transformers (bge-small), Chroma, BM25, Ollama (qwen2.5 3B, llama3.1 8B as judge), FastAPI, Docker, pytest

## The question

MITRE ATT&CK is the encyclopedia of attacker techniques that security teams use every day:
about 700 techniques, each with an ID like **T1003.001** (stealing passwords from LSASS
memory). I built an assistant that answers questions in plain words, like *"how do
attackers steal credentials from memory?"*, using **only** ATT&CK, and cites the
technique IDs it used.

The assistant is the easy part. The real question was: **how do you know it works?**
So most of the project is about measuring it: which search method finds the right
technique, whether the citations are real, and whether answers stick to their sources.

## What I built

1. **Data pipeline.** It downloads a pinned ATT&CK release (v20.1, checked with sha256)
   and parses its 706 live techniques. ATT&CK v18+ moved detection advice into separate
   objects, so the pipeline follows those links. It then splits the text into 1,481
   chunks, counting length with the embedding model's own tokenizer so nothing gets
   silently cut off.
2. **Three search methods behind one interface.** Keyword search (BM25), meaning-based
   search (embeddings in Chroma), and a **hybrid** that merges the two rankings
   (Reciprocal Rank Fusion).
3. **Grounded answers.** The model sees only the top 5 techniques, must cite an ID after
   each claim, and must answer *"NOT COVERED"* instead of guessing.
4. **A test set with a checked answer key.** 50 realistic questions: paraphrased ones,
   sub-techniques, multi-technique questions and off-topic ones. I reviewed every label
   by hand and corrected one. 20 questions are for tuning and 30 are a locked test set.
5. **Answer checks.**
   - Are the cited IDs really among the sources?
   - Does the answer cite the right technique?
   - Does it refuse off-topic questions?
   - Does an AI judge (a *different* model) find every claim in the sources?
   - Does that judge agree with a human (me) on 10 answers?
6. **Engineering.**
   - A FastAPI `/ask` endpoint and a command-line tool.
   - `docker compose up` runs the whole pipeline.
   - 56 unit tests.
   - `make eval` reproduces every number.

## Results (30 test questions, run once with frozen settings)

<div class="figures">
  <figure><img src="{static}/images/projects/attack-rag/retrieval-mrr.png" alt="Test MRR: hybrid 0.88, embeddings 0.76, keywords 0.71, with 95% confidence intervals"><figcaption>Hybrid search ranks the right technique highest. Bars show 95% confidence intervals.</figcaption></figure>
</div>

Search was measured on the 27 on-topic test questions (the 3 off-topic ones have nothing to find).

| Search method | Right technique 1st | In top 5 |
|---|---|---|
| Keywords (BM25) | 61% | 81% |
| Embeddings | 61% | 89% |
| **Hybrid** | **80%** | **96%** |

| Answer check | Result |
|---|---|
| Cited IDs that were really in the sources | 91% (all 4 bad ones from a single answer) |
| Answers citing a correct technique | 74% |
| Real questions wrongly refused | 19% |
| AI judge agrees with a human (10 answers) | 10 / 10 |

## What I found

- **Combining keyword and meaning-based search beats either one alone.** Keywords miss
  paraphrases; embeddings get distracted by single words. In one tuning-set question,
  *"…the Windows 'allow this app' **prompt**"* pulled up **"Prompt Injection"**, an
  attack on AI chatbots.
- **The model sometimes invents citations.** One answer cited three technique IDs
  that **don't exist**. The answer read fluently; only the automatic citation check
  caught it.
- **Small, plausible made-up details are the hardest to spot.** A correct answer about
  changing file dates added one Windows command that was in no source. The AI judge and
  I both caught it.
- **Prompt wording matters a lot for a small model, and not in the expected direction.**
  Of three prompt versions, the more detailed one made the model refuse *more* often,
  and the "friendlier" one made it forget the citation format.
- **The newest ATT&CK changed IDs.** Version 20 moved several common techniques to new
  IDs (e.g. T1562.001 is now T1685). A model trained on older material tends to cite the
  old ones, which is one more reason to check citations automatically.

## What I learned

- **Evaluation is the product.** A chatbot demo is easy. Knowing *how often* it's right,
  and *how* it fails, is the work that matters.
- **A human-checked answer key** is the foundation; a wrong label makes every number
  meaningless.
- **Tune on one set, test once on another**, and pick the winner with a rule written
  before you compare.
- **An LLM judge needs its own check.** I measured its agreement with a human before
  trusting it.
- **Honest limitations.** With 30 test questions the error bars are wide, and the README
  says so.

## Product thinking: the PRD

After building and measuring the assistant, I wrote a short **Product Requirements
Document** for it, the way a product manager would before a team builds the next
version. It answers:

- **Who is it for?** A security analyst in the middle of an investigation (first), and
  a junior analyst who is still learning the attack patterns.
- **What problem does it solve?** Analysts need fast answers they can verify. Today they
  choose between slow but reliable (searching ATT&CK by hand) and fast but untrustworthy
  (a general chatbot that can invent technique IDs).
- **How do we know it works?** Each goal is tied to a measured number, and the PRD also
  says what is *not* measured yet (time saved for real users).
- **What it will not do:** take actions on its own, cover all of cybersecurity, or
  replace the analyst. A human always makes the final call.
- **What comes next, and why:** first raise how often answers cite the correct technique (74% today), then show the
  closest matches as hints when it isn't sure, then test with real users.

**[Read the full PRD on GitHub](https://github.com/OrestisManonas/attack-rag/blob/main/docs/PRD.md)**
