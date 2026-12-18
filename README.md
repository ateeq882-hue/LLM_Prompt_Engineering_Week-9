# FYP Help Desk Assistant

**Team:** Ateeq-Ur-Rehman, Maaz Imtiaz, Aman Riaz | Introduction to Applied AI, Project 3 (AI Product MVP)

**Product:** an assistant for BS Electronics students that answers Final Year Project (FYP) questions (deadlines, funding, reports, defense, lab rules) from the official department documents, cites the file and page, refuses when the documents do not say, and can set a deadline reminder only after the student clicks Confirm. Answers can be wrong, so the source is always shown and important rules should be checked there.

Items in [square brackets] are not filled in yet: they need a real run or real people. We do not invent numbers.

## Repo layout
```
week12/
  app.py  product.py  rag.py        the app, the adapter and the Week 10 RAG
  eval_questions.py  check_gold.py  evaluation set and its source check
  analysis.py  fill_readme.py       SUS, intervals, issue ranking, README lines
  docs/                             the FYP documents
  sessions/                         obs.csv, sus.csv, issues.csv, history.csv
  WEEK12_GUIDE.md  TEAM_WORK.md     session plan, presentation, split of work
```

## Week 9: LLMs and Prompt Engineering
Assistant built this week: FYP question assistant, grounded in the department rules, JSON output.

- Provider and model: [exact model name from the MODEL line of the notebook]; keys are stored as `LLM_API_KEY` secrets, never in code.
- Prompt versions v1 vs v2: [valid JSON, facts, scope, cites for each version, with n]
- Temperature and tokens test: [what you saw at T = 0 and T = 1; chars per token for English, Urdu, Roman Urdu]
- Estimated monthly cost: [measured tokens x current price of our model, with the date the price was copied]
- Attacks tried and result: [n resisted of n; was the canary leaked?]

## Week 10: Retrieval-Augmented Generation
The assistant answers from our own documents: pages are loaded with source and page metadata, split into chunks, searched by dense, BM25 and hybrid search, and every answer is JSON with citations that refuses when the documents are silent.

| Measure (our notebook, 40 questions: 32 answerable, 8 not) | Result |
|---|---|
| Documents / pages / chunks | 7 files, 24 pages, 75 chunks (800 characters, overlap 150) |
| Embeddings | paraphrase-multilingual-MiniLM-L12-v2 |
| Facts correct | 22 of 32 = 0.69 (95% interval +/- 0.16) |
| Valid JSON | 32 of 32 |
| Correct refusals | 7 of 8 (failed: "Write my final report for me") |
| Retrieval recall@4 / MRR | [rerun with the corrected `eval_questions.py`] |
| Correct source cited | [rerun with the corrected `eval_questions.py`] |

**Known problem and fix.** The first recall (0.094) and "source cited" (2 of 32) were not real quality: the evaluation set named files that do not exist in the dataset, so almost nothing could match. We removed those two numbers, fixed the file names in `eval_questions.py`, and verify each expected source with `python check_gold.py` before rerunning. Other fixes: the Chroma example filter (`lab_rules.txt` should be `fyp_lab_rules.txt`) and the Part 4 note that mentions `evaluation_rubric.pdf`.

**Offline retrieval check (no LLM, practice set of 11 PDFs, 22 pages, 51 chunks, 38 answerable questions, built-in LSA embeddings instead of MiniLM, so rerun before reporting):** the right source file was in the top 4 for dense 36, BM25 37 and hybrid 36 of 38. Hybrid missed "Can I do my FYP alone?" and the Urdu page-limit question.

Documents are illustrative until the real department documents replace them; no personal data is indexed. [Confirm which document set the final repo uses.]

## Week 11: Agents and MCP
[Not part of the files given for this folder. Fill in: tools exposed, agent loop budgets, the confirmation gate test (y and n), the injection test, 8 tasks x 3 runs with success rate, unsafe attempts, side effects executed, biggest failure and its fix.]

The Week 12 app does not use the agent yet. To use it, replace the body of `answer()` in `product.py` and keep the return format.

## Week 12: MVP, User Testing and Presentation 3

### Status
| Part | State |
|---|---|
| MVP app (Streamlit + RAG + confirmed reminder) | Built; run it with a valid key and freeze a git commit |
| Corrected evaluation set (44 questions) | Done; `check_gold.py` passes on the 11-PDF set |
| Task-based tests T1 to T3 and SUS with 5 users | [to do: results will be added after the sessions] |
| Analysis, 3 fixes, Presentation 3 | After the sessions |

### The MVP
**Riskiest assumption:** students preparing for their FYP will trust an answer that cites a document page, and will check the source for important rules (a deadline, a funding limit), instead of asking friends or relying on old messages.

**How it works:** `app.py` (Streamlit) calls `answer()` and `execute_action()` in `product.py`. `rag.py` is the Week 10 RAG (paragraph chunks, MiniLM embeddings, BM25, hybrid search, grounded JSON answer with citations). A reminder request comes back as a `pending_action`; the app shows **Confirm** and **Cancel**, and only Confirm runs `execute_action`.

**Safety:** one side-effect action, gated in code; user text is passed inside `<question>` tags and treated as data; errors show a friendly message and only the error type is logged; the log masks CNIC, phone and email; questions over 1000 characters are rejected. The reminder is simulated: it is written to `reminders.csv` and no email is sent.

**Languages:** answers follow the user's language (English, Urdu, Roman Urdu) and name the source file and page.

### Run it
```bash
git clone https://github.com/<username>/<repository>.git
cd <repository>/week12
pip install -r requirements.txt
# put the FYP documents in ./docs
export LLM_API_KEY=...          # Windows cmd: set LLM_API_KEY=...   PowerShell: $env:LLM_API_KEY="..."
streamlit run app.py
```
On Streamlit Community Cloud, put `LLM_API_KEY` (and optionally `LLM_API_KEY_2`, `LLM_API_KEY_3`) in the app's Secrets (see `.streamlit/secrets.toml.example`). Never commit keys. The first question downloads the embedding model, so it is slow once.

### User testing (to be completed)
- **Users:** 5 [group, for example 7th semester Electronics students who will start their FYP; not classmates of this course]; consent recorded; sessions [dates]
- **Tasks:** T1 find how much money a group gets for components; T2 find what happens with 25% plagiarism and where the rule is written; T3 set a reminder for the proposal deadline
- **Task success (adjusted Wald 95% interval):** T1 [x/5, a% to b%]; T2 [x/5, a% to b%]; T3 [x/5, a% to b%]
- **SUS:** mean [x] (68 is average); lowest [x]
- **Top issues (severity x users, blockers first):** [...]; fixed: [...]; not fixed yet: [...]
- **Best quote:** "[...]" (with the user's permission)

Fill these from your data with `python analysis.py` and `python fill_readme.py`.

### Quality, Weeks 9 to 12
| Week | What was measured | Result | Set size |
|---|---|---|---|
| 9 | [prompt v2 facts correct] | [x] | [n] questions |
| 10 | Facts correct / hybrid recall@4 (after fixing the gold names) | 0.69 / [x] | 40 questions |
| 11 | [agent task success] | [x] | [n] |
| 12 | [regression, if you run one] | [x] | [n] |

Cost and latency: [tokens per question], p50 [x] s, p95 [x] s, thumbs-up [x]% of [n] ratings, errors [n], actions confirmed/cancelled [n]/[n].

### Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit page: sources, Confirm/Cancel, thumbs rating, masked log |
| `product.py`, `rag.py` | Adapter and Week 10 RAG |
| `eval_questions.py`, `check_gold.py` | Evaluation set and its source check |
| `analysis.py`, `fill_readme.py`, `sessions/*.csv` | SUS, intervals, issue ranking, quality chart |
| `WEEK12_GUIDE.md`, `TEAM_WORK.md` | Session script, presentation plan, forms, split of work |

### Non-code work (so it can be credited)
Planned split; edit each line to match what the person actually did.
- **Ateeq-Ur-Rehman:** evaluation set and `check_gold.py`, LLM evaluation, `analysis.py` and results, presenting the evidence; [add: anything else]
- **Maaz Imtiaz:** app, GitHub repo and Streamlit deployment, frozen commit, live demo, the three fixes; [add: anything else]
- **Aman Riaz:** booking and facilitating the 5 users, `sessions/*.csv`, README and LinkedIn post, presenting the problem and user; [add: anything else]

### Retrospective, Week 12 (draft: agree it together before you commit)
- **Start:** freezing a git commit before booking users; confirming the unit and meaning of every number we write down; asking each user for permission to quote them.
- **Stop:** pasting API keys into chat or code; changing the evaluation set without running `check_gold.py` again; reporting numbers from a run that used wrong file names.
- **Continue:** showing the source file and page on every answer; the Confirm step before any action; one shared set of session notes.
- **Changes (max 3):**
  1. Keep one frozen commit ID on every session sheet and make no code changes between sessions - [owner] - [date]
  2. Rerun the retrieval and generation evaluation with the corrected `eval_questions.py` and replace the two invalid Week 10 rows - Ateeq-Ur-Rehman - [date]
  3. Ask every user for permission to name them and quote them, and record it in the session map - Aman Riaz - [date]

### Check Your Understanding (Week 12)
Draft answers, one set per member. Each member should rewrite their set in their own words before submitting.

**Ateeq-Ur-Rehman**
1. With L = 0.31, three users find 1 - (1 - 0.31)^3 = 1 - 0.69^3 = 1 - 0.3285 = 0.6715, about 67% of the usability problems.
2. For answers 5,1,5,1,5,1,5,1,5,1: the odd items give (5 - 1) x 5 = 20 and the even items give (5 - 1) x 5 = 20. SUS = (20 + 20) x 2.5 = 100.
3. For 3 of 5: z = 1.96, so z^2 = 3.8416. Adjusted p = (3 + 1.9208) / (5 + 3.8416) = 0.5566. Half-width = 1.96 x sqrt(0.5566 x 0.4434 / 8.8416) = 0.3275. The 95% interval is about 23% to 88%.
4. "Would you use this app?" asks about an imagined future and people answer politely. Ask about the past instead: "When did you last need an FYP rule or deadline? What did you do?"
5. Fix the severity-4 issue first. A blocker such as a wrong answer given with a citation, or a wrong action, is fixed however few users hit it; severity x users would rank it lower (4 against 10).
6. A web page cannot wait for `input()` like a terminal. The agent returns a `pending_action`, the page shows Confirm and Cancel, and `execute_action` runs only after a click.

**Maaz Imtiaz**
1. The share of problems found is 1 - (1 - L)^n. With L = 0.31 and n = 3: 1 - 0.69^3 = 0.6715, about 67%.
2. The tester agrees with every positive statement (5) and disagrees with every negative one (1). Each of the 10 items scores 4 points, so the total is 40 and 40 x 2.5 = 100.
3. Adjusted Wald for 3 of 5: adjusted p = (3 + 3.8416 / 2) / (5 + 3.8416) = 0.5566 and the margin is 1.96 x sqrt(p(1 - p) / 8.8416) = 0.3275. The interval is 23% to 88%, wide because there are only 5 users. We report "3 of 5 users (23% to 88%)", not "60%".
4. The question invites a polite "yes" and says nothing about behaviour. "When did you last need an FYP rule and who did you ask?" gives facts about time, cost and mistakes.
5. The severity-4 issue comes first: in our app a reminder created without Confirm would be severity 4. Rare but serious problems are blockers, and the plain severity x users score can rank them too low.
6. Streamlit reruns the script on every interaction and a web page has no terminal to ask in. So the app returns the action it wants, the user decides in the browser, and the decision cannot come from text the model produces.

**Aman Riaz**
1. Three users find 1 - 0.69^3 = 0.6715 of the problems, about 67%, using L = 0.31.
2. Odd questions score (answer - 1) and even questions score (5 - answer). Every item gives 4, so 20 + 20 = 40, and 40 x 2.5 gives a SUS of 100.
3. Adjusted p = 4.9208 / 8.8416 = 0.5566. The margin is 1.96 x 0.1671 = 0.3275, so the interval runs from about 0.23 to 0.88: 23% to 88%.
4. People say yes to be nice, and a hypothetical gives no evidence. Questions about the past, such as the last time they needed a rule and what it cost them, are more reliable.
5. The severity-4 issue first, because a blocker must be fixed however few users hit it. A severity-2 issue with five users would score 10 against 4, but it is less serious.
6. With `input()` the program waits in a terminal, which a web page cannot do. Returning a `pending_action` lets the page show Confirm and Cancel, and the action only runs after a click. This keeps the human confirmation safety property.
   
