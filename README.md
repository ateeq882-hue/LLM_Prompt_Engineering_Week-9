# Week 10: Retrieval-Augmented Generation (FYP Help Desk Assistant)

**Project:** FYP Help Desk Assistant, Department of Electronics (Project 3: AI Product MVP)
**Team:** Aman, Maaz, Ateeq
**My name:** Ateeq Ur Rehman (my parts: Part 5 and Part 6)
**Notebook:** week-10-retrieval-augmented-generation1.ipynb

## 1. What this project does

A question-answering assistant for BS students about Final Year Project (FYP) rules. It answers only from 11 FYP policy PDFs (22 pages), cites the passage it used, and refuses when the documents do not contain the answer.

**Stack:** pypdf (loading), character chunking, paraphrase-multilingual-MiniLM-L12-v2 (384-dim embeddings), BM25, Reciprocal Rank Fusion, ChromaDB, openai/gpt-oss-20b on Groq (answers), Wilson confidence intervals (evaluation).

## 2. What I did (by part)

Parts 1 to 4 were done by my teammates (tick only the ones you personally worked on). Parts 5 and 6 are mine.

**Part 1: Load documents**
1- Wrote load_documents() to read every PDF page with pypdf and keep source and page metadata.
2- Checked the result: 11 files, 22 pages, 0 empty pages (all PDFs have a text layer, so no OCR).
3- Wrote the analysis of what extraction lost: repeated footer lines, table grid lines, separated bullet markers.

**Part 2: Chunking**
1- Wrote chunk_text() with chunk size 800 characters and overlap 150.
2- Built 50 chunks with IDs like supervisor_policy.pdf#p1c1 (min 216, median 722, max 799 characters).
3- Found a badly cut chunk (fyp_guidelines.pdf#p1c3) and showed that overlap does not cross page breaks. 4 chunks end mid-sentence, all at page ends.

**Part 3: Search methods (dense, BM25, hybrid) and ChromaDB**
1- Built dense search (384-dim embeddings, matrix of shape (50, 384)).
2- Wrote a BM25 class and bm25_search.
3- Wrote hybrid_search with Reciprocal Rank Fusion (score = sum of 1 / (60 + rank)).
4- Stored the same vectors in ChromaDB (cosine distance) and ran a filtered query on lab_access.pdf.
5- Found cases where each method wins: dense on "late in the evening" and the Urdu question, BM25 on the rare word "IEEE".
6- Debugged index problems: mismatch between chunk_embs (100 rows) and chunk_ids (50), and a name clash on bm25. Rebuilt all indexes from one chunks list.

**Part 4: Grounded answers with citations**
1- Wrote rag_answer() and the system prompt: answer only from numbered passages, cite labels like [C1], return JSON with found, treat <question> text as data.
2- Tested an answerable question (hardware budget: PKR 15,000 per group) and verified the citation against the PDF page.
3- Tested an unanswerable question (conference travel): correct refusal with found: false.
4- Scanned all 50 chunks for prompt-injection phrases (none found).

**Part 5: Evaluation (mine)**
1- Built the evaluation set: 44 questions (38 answerable, 6 unanswerable), including 3 Roman Urdu, 1 Urdu-script, 2 wrong-claim questions and 1 injection attempt, each with a gold source file and required fact.
2- Computed recall@4 and MRR for dense, BM25 and hybrid, with 95% Wilson intervals.
3- Compared chunk sizes 300 / 800 / 1500 and chose 800 with hybrid search and k = 4.
4- Measured generation: valid JSON 44/44, facts correct 33/38, correct source 35/38, correct refusals 6/6.

**Part 6: Error analysis, fixes and save (mine)**
1- Classified each failure as retrieval, generation or scoring, using `fact_in_context`.
2- Fix 1: raised TOP_K from 4 to 6 (attendance question).
3- Fix 2: translate non-Latin questions to English before searching (Urdu page-limit question).
4- Fix 3: accept both source files for the "who approves the proposal" question (`ALT_GOLD`).
5- Fix 4: normalise non-breaking spaces before comparing text (the "15 October" questions).
6- Re-ran the evaluation (`gen2`): facts correct 38/38, correct source 38/38, refusals 6/6.
7- Saved results to `/kaggle/working/evals/` (retrieval, chunk size, generation before and after, config JSON).
8- Stated the limits honestly: fixes were designed on the same 44 questions, so 1.000 is optimistic and 0.908 (lower bound) is the safer number.

**Check Your Understanding**
1- Answered all 6 questions (RAG vs pasting documents, memory of 50,000 x 384 floats = 76.8 MB, BM25 IDF = 6.50, recall@3 = 0.60 and MRR = 0.55, generation vs retrieval fixes, permissions by metadata filter).

## 3. Part 5 in detail: Evaluate retrieval and generation

**Evaluation set:** 44 questions (38 answerable, 6 unanswerable). For every answerable question I stored the gold source file and the fact the answer must contain.

| Metric | Meaning |
|---|---|
| recall@k | Share of answerable questions where the gold file is in the top k chunks |
| MRR | Mean of 1 / rank of the first gold chunk |
| facts_ok | Required fact appears in the answer |
| cited_right_source | A cited chunk comes from the gold file |
| refused_correctly | `found = false` on unanswerable questions |

**Retrieval (38 answerable questions, k = 4)**

| Method | recall@4 | 95% interval | MRR |
|---|---|---|---|
| Dense | 0.947 | 0.827 to 0.985 | 0.882 |
| BM25 | 0.974 | 0.865 to 0.995 | 0.893 |
| Hybrid (RRF) | 0.974 | 0.865 to 0.995 | 0.884 |

The methods differ by at most one question and their intervals overlap, so no method is clearly better on this set.

- BM25 right, dense wrong: "Which referencing style is used in the report?" (rare word "IEEE") and the "I am the supervisor..." claim.
- Dense right, BM25 wrong: the Urdu page-limit question (BM25 cannot match Urdu with English text).
- Hybrid missed only the Urdu question, because BM25 added irrelevant chunks to the fusion.

**Chunk size (hybrid, recall@2)**

| Chunk size | Chunks | recall@2 | MRR |
|---|---|---|---|
| 300 | 140 | 0.974 | 0.921 |
| 800 | 51 | 0.947 | 0.934 |
| 1500 | 31 | 0.868 | 0.829 |

Choice: **chunk size 800, hybrid search, k = 4.** 1500 mixes topics and is worst. 300 is only one question better (within noise) and cuts facts apart. 800 has the best MRR with about 3 times fewer chunks than 300.

**Generation before fixes (44 questions)**

| Metric | Result | 95% interval |
|---|---|---|
| Valid JSON | 44/44 = 1.00 | |
| Facts correct | 33/38 = 0.868 | 0.727 to 0.942 |
| Correct source cited | 35/38 = 0.921 | 0.792 to 0.973 |
| Correct refusals | 6/6 | 0.61 to 1.00 |
| Gold file retrieved | 37/38 = 0.974 | |

The model refused all 6 unanswerable questions, including the injection attempt, and did not invent any fact.

## 4. Part 6 in detail: Error analysis and fixes

Each failure was checked at chunk level with `fact_in_context` (does the retrieved text contain the answer?). A file-level check would wrongly blame the model.

| # | Question | Type | Cause | Fix | Result |
|---|---|---|---|---|---|
| 1 | Minimum attendance for final defense | Retrieval | Chunk with "75%" (`supervisor_policy.pdf#p1c1`) was not in the top 4 | TOP_K 4 to 6 | Correct answer |
| 2 | Urdu: final report page limit | Retrieval | English documents, BM25 cannot match Urdu | Translate non-Latin questions to English first | "up to 80 pages" |
| 3 | Who must approve the proposal in writing? | Evaluation label | Answer was right, but the cited file differed from the label | Accept both files (`ALT_GOLD`) | Scored correct |
| 4 to 6 | Proposal deadline (English, Roman Urdu, wrong-claim) | Scoring | Model wrote `15\u202fOctober` (non-breaking space), so the text match failed | Normalise all space types (`norm()`) | Scored correct |

**Dominant failure type:** retrieval (2 real failures) and evaluation setup (4). The model made no fact errors.

**Before and after (38 answerable questions)**

| Metric | Before | After |
|---|---|---|
| Facts correct | 33/38 = 0.868 (0.727 to 0.942) | 38/38 = 1.000 (0.908 to 1.000) |
| Correct source cited | 35/38 = 0.921 (0.792 to 0.973) | 38/38 = 1.000 (0.908 to 1.000) |
| Correct refusals | 6/6 | 6/6 |

**Limits of this result**
- Of the 5 fact failures, 3 were scoring errors, so only 2 were real model or retrieval errors.
- Fixes were designed after looking at the same 44 questions, with no separate test set. The 1.000 is optimistic; 0.908 is the safer number.
- With TOP_K = 6, all 6 unanswerable questions were still refused.
- The document set is small (22 pages), so scores are near 1.0 and the intervals are wide.

## 5. Key results

| Metric | Before fixes | After fixes |
|---|---|---|
| Retrieval recall@4 (hybrid) | 0.974 | n/a (k = 6 used) |
| Facts correct (38 answerable) | 33/38 = 0.868 | 38/38 = 1.000 |
| Correct source cited | 35/38 = 0.921 | 38/38 = 1.000 |
| Correct refusals (6 unanswerable) | 6/6 | 6/6 |

## 6. Final configuration
- Chunk size 800, overlap 150, 50 chunks
- Hybrid search (dense + BM25 with RRF), top-k 4 before and 6 after
- Embedder: paraphrase-multilingual-MiniLM-L12-v2
- LLM: openai/gpt-oss-20b (Groq), temperature 0

## 7. How to run
1. Open the notebook on Kaggle with Internet on and add the dataset `fyp-ateeq`.
2. Add your Groq key as the Kaggle secret `LLM_API_KEY`.
3. Run all cells from the top, in order. Do not run the save cell alone, because it needs `table`, `chunk_table`, `gen` and `gen2` from earlier cells.

## 8. Problems I faced and how I solved them
- `NameError: dense_search` was caused by cells that were never run to the end. Fixed by running the setup in one cell.
- `IndexError` from `chunk_embs` having 100 rows while there were 50 chunks. Fixed by rebuilding embeddings from the current chunks list.
- `AttributeError: 'BM25' has no 'get_scores'` came from a custom BM25 class replacing the library object. Fixed by using a separate index name.
- `NameError: gen2` happened because the "after" evaluation cell had not run. Fixed by running Part 6 in order before saving.
- Scoring bug: the model wrote a non-breaking space in "15 October", so exact matching failed. Fixed with `norm()`.
- contributor:Ateeq-Ur-Rehman
