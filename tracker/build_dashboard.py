import os
D = os.path.dirname(os.path.abspath(__file__))
"""Build dashboard.html from callbacks.csv. Run: python3 build_dashboard.py"""
import csv, datetime as dt, html, collections
COLS = ['date_applied', 'company', 'role', 'cv_used', 'status', 'last_update', 'notes']
def _read(enc):
    return list(csv.DictReader(open(os.path.join(D, 'callbacks.csv'), encoding=enc, newline='')))
try: raw = _read('utf-8-sig')
except UnicodeDecodeError: raw = _read('cp1252')  # Excel 'CSV' on Windows
rows = [{c: (r.get(c) or '').strip() for c in COLS} for r in raw]
rows = [r for r in rows if any(r.values())]
for r in rows: r['status'] = ' '.join(w.capitalize() if i == 0 else w.lower() for i, w in enumerate(r['status'].split()))
CALLBACK = {'Interview', 'In process'}
n = len(rows); cb = sum(r['status'] in CALLBACK for r in rows)
st = collections.Counter(r['status'] for r in rows)
def grp(r):
    c = r['cv_used']
    if '(pipeline)' in c: return 'Pipeline CV (' + c.split()[0] + ')'
    if ' - not sure' in c: return c.split(' - ')[0] + ' CV (guess, not pipeline)'
    return 'Not sure'
by = collections.defaultdict(lambda: [0, 0])
for r in rows:
    g = by[grp(r)]; g[0] += 1; g[1] += r['status'] in CALLBACK
wk = collections.Counter()
for r in rows:
    try: d = dt.date.fromisoformat((r.get('date_applied') or '').strip())
    except ValueError: continue
    wk[d - dt.timedelta(d.weekday())] += 1
COL = {'Interview': '#2a7d4f', 'In process': '#5aa874', 'No reply yet': '#8a94a6', 'Check': '#d39b2a', 'Rejected': '#c0504d'}
def bars(items, mx, color=lambda k: '#3b6fb6', lab=lambda v: str(v)):
    out = []
    for k, v in items:
        w = 0 if mx == 0 else max(2, 100 * v / mx)
        out.append(f'<div class="row"><span class="k">{html.escape(str(k))}</span><span class="bar"><i style="width:{w:.1f}%;background:{color(k)}"></i></span><span class="v">{lab(v)}</span></div>')
    return ''.join(out)
tiles = [('Applications', n), ('Callbacks', cb), ('Callback rate', f'{100*cb/n:.1f}%' if n else '-'),
         ('Rejected', st['Rejected']), ('No reply yet', st['No reply yet'])]
order = ['Interview', 'In process', 'Check', 'No reply yet', 'Rejected']
rate_items = sorted(((k, 100 * v[1] / v[0]) for k, v in by.items()), key=lambda x: -x[1])
trs = ''.join('<tr>' + ''.join(f'<td>{html.escape(r[c])}</td>' for c in ['date_applied','company','role','cv_used','status','last_update','notes']) + '</tr>' for r in sorted(rows, key=lambda r: r['last_update'], reverse=True))
page = f"""<!doctype html><html><head><meta charset="utf-8"><title>Callback tracker</title><style>
body{{font:14px system-ui,sans-serif;margin:32px;color:#1d2433;max-width:1100px}}h1{{margin:0 0 4px}}.sub{{color:#667}}
.tiles{{display:flex;gap:12px;margin:20px 0}}.t{{flex:1;border:1px solid #dde;border-radius:8px;padding:12px}}.t b{{display:block;font-size:26px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:24px}}.card{{border:1px solid #dde;border-radius:8px;padding:14px}}h2{{font-size:15px;margin:0 0 10px}}
.row{{display:flex;align-items:center;gap:8px;margin:5px 0}}.k{{width:190px;font-size:13px}}.bar{{flex:1;background:#f0f2f6;height:14px;border-radius:3px}}.bar i{{display:block;height:100%;border-radius:3px}}.v{{width:60px;text-align:right;font-variant-numeric:tabular-nums}}
table{{border-collapse:collapse;width:100%;font-size:12px;margin-top:24px}}td,th{{border-bottom:1px solid #eee;padding:4px 6px;text-align:left}}
</style></head><body><h1>Callback tracker</h1><div class="sub">Applications since {html.escape(min((r['date_applied'] for r in rows if r['date_applied']), default='-'))} · callback = interview or next step · updated {dt.date.today():%d %b %Y}</div>
<div class="tiles">{''.join(f'<div class="t">{k}<b>{v}</b></div>' for k, v in tiles)}</div>
<div class="grid"><div class="card"><h2>Status</h2>{bars([(s, st[s]) for s in order], max(st.values(), default=1), lambda k: COL.get(k, '#8a94a6'))}</div>
<div class="card"><h2>Callback rate by CV</h2>{bars(rate_items, max([v for _, v in rate_items] + [1]), lab=lambda v: f'{v:.0f}%')}
<div class="sub" style="margin-top:8px">{' · '.join(f'{html.escape(k)}: {v[1]}/{v[0]}' for k, v in by.items())}</div></div>
<div class="card" style="grid-column:1/3"><h2>Applications per week</h2>{bars([(f'w/c {k:%d %b}', v) for k, v in sorted(wk.items())], max(wk.values(), default=1))}</div></div>
<table><tr><th>Applied</th><th>Company</th><th>Role</th><th>CV</th><th>Status</th><th>Last update</th><th>Notes</th></tr>{trs}</table></body></html>"""
open(os.path.join(D, 'dashboard.html'), 'w', encoding='utf-8').write(page)
print(f'{n} applications, {cb} callbacks')
