"""Fill the numeric lines of the Week 12 README from your real data.

Run AFTER you have entered the sessions in sessions/*.csv and used the app:
    python fill_readme.py
It prints ready-to-paste lines (it never edits your README and never invents
numbers: anything without data prints as [missing]). Copy them into the
"User testing" and "Quality" parts of README.md.
"""
import os
import analysis

os.chdir(os.path.dirname(os.path.abspath(__file__)))
r = analysis.compute()

print('--- Task success (adjusted Wald 95% interval) ---')
if 'tasks' in r:
    parts = [f"{t.task.split()[0]} {t.successes} of {t.n} users "
             f"(interval {t.interval})" for t in r['tasks'].itertuples()]
    print('- **Task success:** ' + '; '.join(parts))
else:
    print('- **Task success:** [missing: fill sessions/obs.csv]')

print('\n--- SUS ---')
if 'sus' in r:
    s = r['sus']['SUS']
    print(f"- **SUS:** mean {s.mean():.1f} (68 is average); lowest "
          f"{s.min():.1f} from {s.idxmin()}; highest {s.max():.1f}")
else:
    print('- **SUS:** [missing: fill sessions/sus.csv]')

print('\n--- Top issues (blockers first) ---')
if 'issues' in r:
    for i, row in enumerate(r['issues'].head(5).itertuples(), 1):
        tag = ' [BLOCKER]' if row.blocker else ''
        print(f"{i}. {row.issue} (severity {row.severity_0_to_4} x "
              f"{row.users_affected} users = {row.priority}){tag}")
else:
    print('[missing: fill sessions/issues.csv]')

print('\n--- App log ---')
if 'log' in r:
    g = r['log']
    up = f"{g['up']:.0%} of {g['ratings']} ratings" if g['ratings'] else 'no ratings'
    print(f"Cost and latency: p50 {g['p50']:.1f} s, p95 {g['p95']:.1f} s, "
          f"thumbs-up {up}, errors {g['errors']}, actions confirmed/cancelled "
          f"{g['confirmed']}/{g['cancelled']}; {g['questions']} questions.")
else:
    print('[missing: feedback_log.csv appears after you use the app]')
