# Team work split: FYP Help Desk (Week 12)

Team: **Ateeq-Ur-Rehman, Maaz Imtiaz, Aman Riaz**.
This is a proposed split that follows the speaker plan in `WEEK12_GUIDE.md`. Change any line the team disagrees with, and record who really did what in the README.

## Ateeq-Ur-Rehman: Evaluation, data and evidence
| Task | Files | Done |
|---|---|---|
| Put the 11 PDFs in `docs/`, run `python check_gold.py`, fix wrong gold sources | `docs/`, `eval_questions.py` | [ ] |
| Run the LLM evaluation on the 44 questions (facts, valid JSON, refusals, recall@4 with MiniLM) | `eval_questions.py`, `rag.py` | [ ] |
| Fill `sessions/history.csv` (weeks 9 to 12) from real runs | `sessions/history.csv` | [ ] |
| Run `python analysis.py` and `python fill_readme.py`, make the weeks 9 to 12 chart | `analysis.py`, `fill_readme.py` | [ ] |
| Fill the Results table in the README | `README.md` | [ ] |
| Presentation: Evidence (5:30 to 8:00) and narrate the live demo | slides | [ ] |
| Answer one question in Q&A | | [ ] |

## Maaz Imtiaz: App, deployment and demo
| Task | Files | Done |
|---|---|---|
| Run the app locally with a valid `LLM_API_KEY`, confirm the model name works | `app.py`, `rag.py` | [ ] |
| Create the GitHub repo, push the code (no real key), confirm `.gitignore` | repo | [ ] |
| Deploy on Streamlit Community Cloud, add `LLM_API_KEY` in Secrets | Streamlit Cloud | [ ] |
| Make the 3 fixes after user testing (severity-4 issues first) | `app.py`, `product.py`, `rag.py` | [ ] |
| Record the 90-second backup demo, test a local run | video | [ ] |
| Presentation: drive the live demo (1:30 to 5:30), Changes and next steps (8:00 to 10:00) | | [ ] |
| Answer one question in Q&A | | [ ] |

## Aman Riaz: User research and documentation
| Task | Files | Done |
|---|---|---|
| Book 5 real users from ONE group (not classmates), get consent | session sheet | [ ] |
| Facilitate the sessions and take notes (T1, T2, T3, SUS) | session sheet | [ ] |
| Enter the data in `sessions/obs.csv`, `sus.csv`, `issues.csv` | `sessions/` | [ ] |
| Write the "Write it" answers: 3 changes, 1 issue not fixed, support or contradict the assumption | `WEEK12_GUIDE.md` | [ ] |
| Finish the README: users, quote, non-code work, retrospective | `README.md` | [ ] |
| LinkedIn post with real numbers only | | [ ] |
| Presentation: Problem and user (0:00 to 1:30) | | [ ] |
| Answer one question in Q&A | | [ ] |

## Shared
| Task | Who |
|---|---|
| Cross-team test of another team's app (form in `WEEK12_GUIDE.md`) | all three |
| Peer evaluation (individual, on the course form, not in the repo) | each member |
| Retrospective: Start / Stop / Continue and up to 3 changes with owner and date | all three |
| Rehearse the 10-minute talk, every member speaks | all three |
| Run `git shortlog -sn` before the peer evaluation | Maaz |

## Order
1. Maaz: app runs, repo pushed. Ateeq: `check_gold.py` passes.
2. Ateeq: LLM evaluation. Aman: book users (in parallel).
3. Aman and Maaz: sessions on the frozen commit.
4. Ateeq: analysis. Maaz: fixes. Aman: write-up.
5. All: demo recording, rehearsal, cross-team test, retrospective.
