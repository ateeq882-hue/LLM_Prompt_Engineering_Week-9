"""Week 12 analysis. Reads YOUR session data (no example numbers inside).

Fill these CSVs (templates are in sessions/):
  sessions/obs.csv      user,task,success,seconds,errors      (one row per user x task)
  sessions/sus.csv      user,Q1..Q10                           (answers 1-5)
  sessions/issues.csv   issue,severity_0_to_4,users_affected
  sessions/history.csv  week,facts_correct,retrieval_recall,agent_task_success,eval_questions
  feedback_log.csv      written by app.py

Run from the week12 folder:  python analysis.py
Each section is skipped with a clear message if its data is missing or empty,
so you can run it at any time (it no longer crashes on empty templates).
"""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)


def load(path):
    """Return a DataFrame, or None if the file is missing or has no rows."""
    if not os.path.exists(path):
        print(f'[skip] {path} not found.')
        return None
    df = pd.read_csv(path)
    if df.empty:
        print(f'[skip] {path} has no rows yet.')
        return None
    return df


def sus_score(row):
    odd = sum(row[f'Q{i}'] - 1 for i in (1, 3, 5, 7, 9))   # positive items
    even = sum(5 - row[f'Q{i}'] for i in (2, 4, 6, 8, 10))  # negative items
    return (odd + even) * 2.5


def adjusted_wald(successes, n, z=1.96):
    """95% interval for a success rate from a small sample (Sauro)."""
    p = (successes + z ** 2 / 2) / (n + z ** 2)
    half = z * np.sqrt(p * (1 - p) / (n + z ** 2))
    return max(0, p - half), min(1, p + half)


def compute():
    """Return the headline numbers as a dict (also used by fill_readme.py)."""
    out = {}
    sus = load('sessions/sus.csv')
    if sus is not None:
        sus = sus.set_index('user')
        sus['SUS'] = sus.apply(sus_score, axis=1)
        out['sus'] = sus
    obs = load('sessions/obs.csv')
    if obs is not None:
        rows = []
        for task, g in obs.groupby('task'):
            s, n = int(g.success.sum()), len(g)
            lo, hi = adjusted_wald(s, n)
            rows.append({'task': task, 'successes': s, 'n': n,
                         'success': f'{s}/{n}',
                         'interval': f'{lo:.0%} to {hi:.0%}',
                         'median seconds': int(g.seconds.median()),
                         'mean errors': round(g.errors.mean(), 1)})
        out['tasks'] = pd.DataFrame(rows)
        out['n_users'] = obs.user.nunique()
    issues = load('sessions/issues.csv')
    if issues is not None:
        issues['priority'] = issues.severity_0_to_4 * issues.users_affected
        issues['blocker'] = issues.severity_0_to_4 == 4
        out['issues'] = issues.sort_values(['blocker', 'priority'],
                                           ascending=[False, False])
    log = load('feedback_log.csv')
    if log is not None:
        answers = log[log.kind == 'answer'].copy()
        answers['sec'] = pd.to_numeric(
            answers.extra.astype(str).str.rstrip('s'), errors='coerce')
        ratings = log[log.kind == 'rating']
        out['log'] = {
            'questions': len(answers),
            'p50': answers.sec.median() if len(answers) else float('nan'),
            'p95': answers.sec.quantile(0.95) if len(answers) else float('nan'),
            'ratings': len(ratings),
            'up': (ratings.extra == 'up').mean() if len(ratings) else float('nan'),
            'errors': int((log.kind == 'error').sum()),
            'confirmed': int((log.kind == 'action').sum()),
            'cancelled': int((log.kind == 'action_cancelled').sum()),
        }
    return out


if __name__ == '__main__':
    r = compute()

    if 'sus' in r:
        sus = r['sus']
        print(sus['SUS'].to_string())
        print(f"\nMean SUS {sus['SUS'].mean():.1f} (about 68 is average)")
        low = sus['SUS'].idxmin()
        print(f"Lowest: {low} at {sus['SUS'].min():.1f} - read that person's "
              f"notes before reporting the mean.\n")

    if 'tasks' in r:
        print(r['tasks'].drop(columns=['successes', 'n']).to_string(index=False))
        n = r['n_users']
        print(f"\nUsers: {n}. Problems found by n users (L=0.31): "
              f"{1 - (1 - 0.31) ** n:.0%}\n")

    if 'issues' in r:
        print(r['issues'].to_string(index=False))

    if 'log' in r:
        g = r['log']
        up = f"{g['up']:.0%}" if g['ratings'] else 'n/a'
        print(f"\nQuestions: {g['questions']} | latency p50 {g['p50']:.1f}s, "
              f"p95 {g['p95']:.1f}s")
        print(f"Thumbs up: {up} of {g['ratings']} ratings | errors: "
              f"{g['errors']} | actions confirmed/cancelled: "
              f"{g['confirmed']}/{g['cancelled']}")

    hist = load('sessions/history.csv')
    if hist is not None:
        cols = ['facts_correct', 'retrieval_recall', 'agent_task_success']
        ax = hist.set_index('week')[cols].plot(marker='o')
        ax.set_ylim(0, 1)
        ax.set_xticks(hist.week)
        ax.set_ylabel('share')
        ax.set_title('Our product, week by week')
        plt.savefig('quality_weeks_9_12.png', dpi=150, bbox_inches='tight')
        print('\n' + hist.to_string(index=False))
        print('Saved quality_weeks_9_12.png')
