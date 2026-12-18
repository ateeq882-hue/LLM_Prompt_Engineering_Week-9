"""Check each gold source in eval_questions.py against the real documents.

Run:  python check_gold.py          (documents in ./docs or DOCS_DIR)
For every answerable question it lists which files contain ALL the required
phrases. Fix the gold file in eval_questions.py where the guess is wrong.
Also reports every file name in EVAL that does not exist.
"""
import rag
from eval_questions import EVAL

pages = rag.load_documents(rag.DOCS_DIR)
by_file = {}
for p in pages:
    by_file.setdefault(p['source'], []).append(p['text'])
text = {f: ' '.join(v).lower() for f, v in by_file.items()}
print('Files:', ', '.join(sorted(text)) or 'NONE (copy the documents to docs/)')

bad = 0
for q, gold, must in EVAL:
    if gold is None:
        continue
    holders = [f for f, t in text.items() if all(m.lower() in t for m in must)]
    ok = gold in holders
    if gold not in text:
        status = 'MISSING FILE'
    elif ok:
        status = 'ok'
    else:
        status = 'CHECK'
    if status != 'ok':
        bad += 1
        print(f'[{status}] {q[:60]}\n    gold: {gold}\n    files containing '
              f'{must}: {holders or "none"}')
print(f'\n{len(EVAL)} questions, {bad} to review. A phrase like "3" matches '
      'many files, so "ok" is only a weak check; for those read the page.')
