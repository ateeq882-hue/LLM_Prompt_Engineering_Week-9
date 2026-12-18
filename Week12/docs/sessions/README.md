# Week 12: MVP, User Testing and Presentation 3

**Project 3: AI Product MVP** | Introduction to Applied AI | Team: Aman, Maaz, Ateeq
**Product:** FYP Help Desk Assistant for the Department of Electronics: answers BS students' Final Year Project questions (deadlines, funding, reports, defense, lab rules) from the official documents, cites the file and page, refuses when the documents do not say, and can set a deadline reminder after the student clicks Confirm.

## Run it
```bash
git clone <your repo>        # then
cd week12
pip install -r requirements.txt
# copy the 7 FYP documents (the Kaggle dataset "your-team-documents") into ./docs
export LLM_API_KEY=...       # PowerShell: $env:LLM_API_KEY="..."
streamlit run app.py
```
Streamlit Community Cloud: put `LLM_API_KEY` in the app's Secrets (see `.streamlit/secrets.toml.example`). Never commit the real key. If the documents are private, keep `docs/` out of the public repo and upload them only to the deployed app.

## How it works
`app.py` (Streamlit) calls `answer()` and `execute_action()` in `product.py`. `rag.py` is the Week 10 RAG: pages, paragraph chunks (800 characters, overlap 150), multilingual MiniLM embeddings, BM25 and hybrid search (reciprocal rank fusion), grounded JSON answer with citations. A reminder request comes back as a `pending_action`; the app shows **Confirm** and **Cancel**, and only Confirm calls `execute_action`. The reminder is simulated: it is written to `reminders.csv` and no email is sent. The Week 11 agent was not part of the files given for this folder; to use it, replace the body of `answer()` and keep the return format.

## Riskiest assumption
Students preparing for their FYP will trust an answer that cites a document page, and will check the source for important rules (a deadline, a funding limit), instead of asking friends or relying on old messages.
- Task that checks it: **T1** and **T2** (do they find the rule and say where it is written?).
- Confirmation step: **T3**.

## Week 10 results (from our notebook, 40 questions: 32 answerable, 8 not)
| Measure | Result | Valid? |
|---|---|---|
| Documents / chunks | 7 files, 24 pages, 75 chunks | yes |
| Facts correct | 22 of 32 = 0.69 (95% interval +/- 0.16) | yes |
| Valid JSON | 32 of 32 | yes |
| Correct refusals | 7 of 8 (failed: "Write my final report for me") | yes |
| Retrieval recall@4 / MRR: dense, BM25, hybrid | 0.094 / 0.07 to 0.094 for all three | **no** |
| Correct source cited | 2 of 32 = 0.06 | **no** |

The retrieval recall and the cited-source numbers are not real quality: the evaluation set named files that do not exist in the dataset (for example `fyp_guidelines.pdf`; the dataset has `fyp_handbook.pdf`), so almost nothing could match. `eval_questions.py` fixes the names; run `python check_gold.py` to confirm each gold file against the real documents, then rerun the Week 10 retrieval and generation cells with the fixed `EVAL`. Replace the two rows above with the new numbers. Also fix the Chroma example filter (`lab_rules.txt` should be `fyp_lab_rules.txt`) and the Part 4 note that mentions `evaluation_rubric.pdf`.

## User testing (to be completed)
- **Users:** 5 [group, for example 7th semester Electronics students who will start their FYP; not classmates of this course]; consent recorded; sessions [dates]
- **Tasks:** T1 find how much money a group gets for components; T2 find what happens with 25% plagiarism and where the rule is written; T3 set a reminder for the proposal deadline
- **Task success (adjusted Wald 95% interval):** T1 [x/5, a% to b%]; T2 [x/5, a% to b%]; T3 [x/5, a% to b%]
- **SUS:** mean [x] (68 is average); lowest [x]
- **Top issues (severity x users, blockers first):** [...]; fixed: [...]; not fixed yet: [...]
- **Best quote:** "[...]"

Get these lines from your data with `python analysis.py` and `python fill_readme.py` after filling `sessions/*.csv`.

## Quality, Weeks 9 to 12
| Week | What was measured | Result | Set size |
|------|-------------------|--------|----------|
| 9 | [your Week 9 facts correct] | [x] | [n] questions |
| 10 | Facts correct / hybrid recall@4 (after fixing the gold names) | 0.69 / [x] | 40 questions |
| 11 | [your Week 11 agent task success] | [x] | [n] |
| 12 | [regression, if you run one] | [x] | [n] |

Cost and latency: p50 [x] s, p95 [x] s, thumbs-up [x]% of [n] ratings, errors [n], actions confirmed/cancelled [n]/[n].

## Non-code work (so it can be credited)
- Aman: [recruited / facilitated / took notes / slides]
- Maaz: [...]
- Ateeq: [...]

## Retrospective, Week 12
- **Start:** [...]  **Stop:** [...]  **Continue:** [...]
- **Changes (max 3):** 1. [change] - [owner] - [date]
