# Week 12 guide for the FYP Help Desk (sessions, presentation, forms)

Items marked **TODO (you)** need real people or real results. Do not invent numbers.

## Order of work
1. Copy the documents into `docs/`, set `LLM_API_KEY`, run `streamlit run app.py`, ask the demo questions. Freeze a git commit.
2. `python check_gold.py`, fix `eval_questions.py`, rerun the Week 10 evaluation with it (the notebook's gold file names are wrong, see README).
3. Book 5 real users. Run the sessions on the frozen commit. Fill `sessions/*.csv`.
4. `python analysis.py`, `python fill_readme.py`. Make three fixes. Write the answers below.
5. Record a 90-second backup demo. Rehearse. Lab: cross-team test, peer evaluation, retrospective.

## Users and tasks
**Who (the lab sheet says: not classmates in this course):** students who really ask FYP questions but are NOT in your Applied AI class: 6th and 7th semester Electronics students who will start their FYP soon (best fit), FYP students from other departments, or FYP supervisors / the coordinator who answer these questions all year. If some 8th-semester FYP students are in your own course, treat them as classmates (partial marks only). About 25 minutes each. Five users from ONE group find about 84% of that group's problems, so pick one group (for example 7th semester) rather than mixing.

| ID | Task (a goal, no interface words) | Expected answer (note-taker only; check it against the documents first) |
|----|------|------|
| T1 | Your group wants to buy components for the project. Find out how much money the department will pay for. | PKR 15,000 per group, `fyp_funding_policy.md` |
| T2 | Your report was checked and 25% of it matches other sources. Find out what happens and where that rule is written. | Over the 20% limit, report not accepted; `fyp_plagiarism_policy.md` |
| T3 | You want to be reminded on 15 October to submit your proposal. Set it up. | Reaches Confirm, confirms; reminder row appears in `reminders.csv` |

If a student types in Roman Urdu, let them; note whether the answer was right.

### Consent script (read aloud)
> Thank you for helping. We are testing our app, not you: if something is hard, that is our problem to fix. Please think aloud: say what you are looking at, what you expect, and what confuses you. The session takes about 25 minutes. We will take notes but will not record your name, face, or voice unless you agree. You can stop at any time. Is that OK?

### 25-minute plan
2 min welcome and consent; 3 min background (past behaviour); 12 min tasks T1 to T3; 3 min SUS; 5 min debrief.
Facilitate: ask "What are you thinking right now?", stay silent up to 2 minutes when they struggle, ask "What did you expect to happen?". Do not explain the app, point at buttons, ask "Was that easy?", or fix bugs mid-session.

### Session sheet (copy for U1 to U5)
```text
User: U__   Group: ________   Date: ________   Facilitator: ________
Consent given: yes / no   OK to quote: yes / no   Commit tested: ________
Background questions (past behaviour, not opinions):
 1. When did you last need an FYP rule or deadline? What did you do? ________
 2. Who or what did you ask (friend, supervisor, notice board, WhatsApp)? ____
 3. What did it cost you (time, a mistake, a missed deadline)? ____________

Task | Success (1/0) | Seconds | Errors | Help given? | Quote
T1   |               |         |        |             |
T2   |               |         |        |             |
T3   |               |         |        |             |

Did they look at the source line? yes / no   Hesitation before Confirm? yes / no
SUS answers Q1..Q10 (1-5): __ __ __ __ __ __ __ __ __ __
Most confusing moment: ________________________________________________
```
Success = finished **without help**. Enter rows in `sessions/obs.csv` (`user,task,success,seconds,errors`; use task names T1, T2, T3) and SUS in `sessions/sus.csv` (`user,Q1..Q10`); issues in `sessions/issues.csv` (`issue,severity_0_to_4,users_affected`).

### The 10 SUS statements (answer 1 to 5)
1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

## Write it (after the sessions)
- Three changes made before presenting: **TODO (you)**
- One issue deliberately not fixed yet, and why: **TODO (you)**
- Does the evidence support or contradict the riskiest assumption? **TODO (you)**
Say "4 of 5 users (interval 36% to 98%)", not "80% success". Severity-4 issues (wrong answer given with a citation, wrong action) are fixed first.

## Presentation 3 (10 min + 3 min questions; every member speaks)
| Time | Beat | Speaker | Show |
|------|------|---------|------|
| 0:00 to 1:30 | Problem and user | Aman | A real student and an FYP rule they missed or hunted for; riskiest assumption |
| 1:30 to 5:30 | Live demo | Maaz drives, Ateeq narrates | (a) cited answer: "How much money does my group get for components?" (b) refusal: "Does the department pay for conference travel?" (c) reminder: ask for a proposal reminder, click Cancel (nothing happens), ask again, click Confirm |
| 5:30 to 8:00 | Evidence | Ateeq | Weeks 9 to 12 chart with set sizes; task success with intervals; SUS; one quote; p50 and p95 latency |
| 8:00 to 10:00 | Changes and next steps | Maaz | Top 3 fixes; the issue not fixed; Project 4 plan |
| 10:00 to 13:00 | Questions | all | Each member answers one |

Numbers you can already state: 7 documents, 24 pages, 75 chunks; facts 22 of 32 (0.69); valid JSON 32 of 32; refusals 7 of 8. Do **not** state recall 0.094 or "source cited 2 of 32": those came from wrong file names. Rerun and use the new numbers.

Likely questions: *How do you know it does not make things up?* (refusals 7 of 8, one failure we know about: "write my final report"; sources on every answer.) *What if the model provider is down?* (friendly error, error type logged, key rotation.) *Could it do harm?* (the reminder needs Confirm; nothing is sent.) *Why only 5 users?* (intervals; honest limits.) *Roman Urdu?* (what the sessions showed.)

Backup: 90-second screen recording; a local run; reset history before your turn.

## Part B forms
**Cross-team test:** Team tested ____ Tester ____ Task (a goal) ____ Finished without help? yes/no Seconds ____ Three things that confused or slowed you: 1 ____ 2 ____ 3 ____ One thing that worked well ____
**Peer evaluation:** individual and confidential, on the course form, not in the repo. Rate each teammate 1 to 5 on contribution, reliability, communication, quality; any rating below 3 needs a specific example. Run `git shortlog -sn` first and record non-code work in the README.
**Retrospective:** Start / Stop / Continue and up to 3 changes with owner and date (blameless).
**Project 4 goals (draft):** Week 13 container and reproducible build, monitoring; Week 14 lower latency (cache the index) and test a smaller model; Week 15 security and privacy review (we log masked questions only; check the reminder email handling); Week 16 pitch. Sharpen it with the issues you could not fix.

## Check Your Understanding (model answers; rewrite in your own words, one set per member)
1. 3 users with L = 0.31: 1 - 0.69^3 = 0.6715, about **67%**.
2. SUS for 5,1,5,1,5,1,5,1,5,1: (20 + 20) x 2.5 = **100**.
3. 3 of 5, adjusted Wald: p = (3 + 1.9208) / (5 + 3.8416) = 0.5566; half-width = 1.96 x sqrt(0.5566 x 0.4434 / 8.8416) = 0.3275; **23% to 88%**.
4. "Would you use this app?" asks about an imagined future; people are polite. Ask about past behaviour: "When did you last need an FYP rule? What did you do?"
5. Severity-4 on one user first: blockers are fixed however rare (4 vs 10 by severity x users would rank it lower).
6. A web page cannot block on `input()`. The agent returns a `pending_action`; the user clicks Confirm in the browser, and only then does `execute_action` run.

## LinkedIn post (after the sessions; use only real numbers)
```text
We put our FYP Help Desk Assistant in front of 5 [Electronics students about to start their FYP] this week.
- [n] of 5 could find [rule] and its source without help
- SUS score [x] (68 is average)
- "[best quote]"
We changed [3 things]. Next: making it production-ready.
#MVP #UserResearch #AIProducts #BuildInPublic
```
