"""Adapter between app.py and OUR product (Week 10 RAG).

  answer(question, history) -> {'answer': str, 'sources': [str],
                                'pending_action': dict | None}
  execute_action(action)    -> str

Questions go to the Week 10 RAG (rag.py). One action with a side effect is
offered: a deadline reminder ("remind me on 15 October, my email is ...").
It comes back as a pending_action; nothing happens until the user clicks
Confirm in app.py. The reminder is SIMULATED: it is written to reminders.csv
and no email is sent. To use your Week 11 agent instead, replace the body of
answer() and keep the return format.
"""
import csv
import os
import re
from datetime import datetime

import rag

HERE = os.path.dirname(os.path.abspath(__file__))
REMINDERS = os.path.join(HERE, 'reminders.csv')
MONTHS = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()
INTENT = re.compile(r'\bremind(er)?\b|yaad\s*dil', re.I)
EMAIL = re.compile(r'\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b')
DATE = re.compile(r'\b(\d{1,2})(?:st|nd|rd|th)?\s+(' + '|'.join(MONTHS) +
                  r')[a-z]*\b', re.I)


def _reminder(question):
    email, date = EMAIL.search(question), DATE.search(question)
    if not (email and date):
        missing = ' and '.join(x for x, ok in
                               (('your email', email), ('the date', date))
                               if not ok)
        return {'answer': f'I can set a reminder. Please tell me {missing}, '
                          'for example: "Remind me on 15 October, my email '
                          'is name@example.com".',
                'sources': [], 'pending_action': None}
    day, mon = int(date.group(1)), date.group(2)[:3].title()
    rest = EMAIL.sub('', DATE.sub('', question))
    rest = re.sub(r'[,;]?\s*(and\s+)?my\s+e-?mail(\s+address)?(\s+is)?', ' ', rest, flags=re.I)
    rest = re.sub(r'\s+', ' ', rest).strip(' .,')
    m = re.search(r'\bto\s+(.+)$', rest, flags=re.I)
    msg = (m.group(1) if m else '').strip(' .,') or 'FYP deadline reminder'
    return {'answer': 'I can set that reminder for you. Please confirm.',
            'sources': [],
            'pending_action': {
                'tool': 'create_reminder',
                'args': {'email': email.group(0), 'due': f'{day} {mon}',
                         'message': msg},
                'summary': f'Remind {email.group(0)} on {day} {mon}: '
                           f'"{msg}"'}}


def answer(question: str, history: list) -> dict:
    q = (question or '').strip()
    if INTENT.search(q):
        return _reminder(q)
    out = rag.rag_answer(q)
    found = out.get('found')
    return {'answer': out.get('answer', ''),
            'sources': rag.sources_of(out) if found else [],
            'pending_action': None}


def execute_action(action: dict) -> str:
    """Run a confirmed action. Simulated: writes reminders.csv, sends nothing."""
    if action.get('tool') != 'create_reminder':
        return 'Unknown action. Nothing was done.'
    a = action['args']
    new = not os.path.exists(REMINDERS)
    with open(REMINDERS, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if new:
            w.writerow(['created', 'email', 'due', 'message'])
        w.writerow([datetime.now().isoformat(timespec='seconds'),
                    a['email'], a['due'], a['message']])
    return f"Done (simulated, no email is sent in this prototype): " \
           f"{action['summary']}"
