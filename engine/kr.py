#!/usr/bin/env python3
"""KESTREL training range: learner tool for every course. Author: Paul Gault. Standard library only.

  kr list                              courses with a lab and their forms
  kr start CODE [--form P|P2|R1|R2|R3] [--no-hints]
                                       P = practice (full feedback). Sets up work/CODE/
                                       P2 = a second practice form (a combined case) where a pack has one; it works in work/CODE-P2/.
                                       R1, R2 = timed rehearsals, R3 = the practice Final Practical: fresh data, no hints (work/CODE-R1/ ...).
                                       --no-hints runs any form under Final Practical conditions (also: export KR_NO_HINTS=1).
                                       Every lab here is practice only. The graded Final Practicals are part of each track's
                                       Final Evaluation, which staff run in person, not this repository.
  kr tables                            tables in your lab data
  kr sql "select ..."                  quick SQL over the lab tables (SQLite; works everywhere)
  kr query "<KQL>" | -f file.kql       KQL in the Kusto emulator (Sentinel-style; needs the KQL workspace)
  kr check [--no-hints]                preflight: is every answer field filled in and well formed? (--no-hints: status only)
  kr submit --learner USER [--task T] [--no-hints]
                                       send answers to the grader; saves a signed score report in results/.
                                       R forms, --no-hints or KR_NO_HINTS=1: met or not met per check, no feedback and no hints.
"""
import argparse, csv, glob, json, os, re, shutil, sqlite3, sys, time, urllib.request, urllib.error, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRADER = os.environ.get('GRADER_URL', 'https://kestrel-range-grader.onrender.com').rstrip('/')
KUSTO = os.environ.get('KUSTO_URL', 'http://localhost:8080').rstrip('/'); DB = 'NetDefaultDB'
STATE = os.path.join(ROOT, 'work', '.state.json')
def packs(): return sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, 'packs', '*')) if os.path.exists(os.path.join(p, 'pack.json')))
def pack(code): return json.load(open(os.path.join(ROOT, 'packs', code, 'pack.json')))
def state(): return json.load(open(STATE)) if os.path.exists(STATE) else sys.exit('Run first: python3 engine/kr.py start <CODE> --form P')
def practice(form): f = str(form or '').upper(); return f.startswith('P') or f.startswith('R')   # R1, R2, R3: rehearsal sets (no attempt limit)
def rehearsal(form): return str(form or '').upper().startswith('R')
def no_hints(a, st=None):
    """Final Practical conditions: R forms always; any form with --no-hints, KR_NO_HINTS=1 or a start made with --no-hints."""
    return bool(getattr(a, 'no_hints', False) or os.environ.get('KR_NO_HINTS', '').strip().lower() in ('1', 'yes', 'true', 'on')
                or (st and (st.get('no_hints') or rehearsal(st.get('form')))))
def wname(code, form): return code if form == 'P' else f'{code}-{form}'
def wdir(st): return os.path.join(ROOT, 'work', wname(st['code'], st.get('form', 'P')))
def meta(p, form):
    """Tables and fields for one form. A pack may give a second practice form its own tables and fields under form_meta."""
    m = (p.get('form_meta') or {}).get(form) or {}
    return dict(tables=m.get('tables', p['tables']), fields=m.get('fields', p['fields']), template=m.get('template', 'answers.template.json'))
def cmd_list(a):
    for c in packs():
        p = pack(c); print(f'{c:8} {p["title"]:44} engine {p["engine"]:6} forms {",".join(p["forms"])}  ' + (f'Final Practical {p["time_limit"]} min' if p.get('time_limit') else 'practice only'))
def cmd_start(a):
    c = a.code.upper(); p = pack(c)
    a.form = a.form.upper()
    if not practice(a.form): sys.exit('Labs in this repository are practice only: use --form P, P2, R1, R2 or R3 where the pack has it (see the lab guide). The graded Final Practicals are part of each track\'s Final Evaluation, not this repository.')
    if a.form not in p['forms']: sys.exit('Forms available: ' + ', '.join(p['forms']))
    m = meta(p, a.form); d = os.path.join(ROOT, 'work', wname(c, a.form)); os.makedirs(os.path.join(d, 'data'), exist_ok=True)
    for f in glob.glob(os.path.join(d, 'data', '*.csv')): os.remove(f)   # only this form's tables
    for f in glob.glob(os.path.join(ROOT, 'packs', c, 'data', a.form, '*.csv')): shutil.copy(f, os.path.join(d, 'data'))
    ap = os.path.join(d, 'answers.json')
    if not os.path.exists(ap) or a.reset: shutil.copy(os.path.join(ROOT, 'packs', c, m['template']), ap)
    os.makedirs(os.path.join(ROOT, 'work'), exist_ok=True)
    nh = no_hints(a, dict(form=a.form))
    json.dump(dict(code=c, form=a.form, no_hints=nh, started=dt.datetime.now(dt.timezone.utc).isoformat()), open(STATE, 'w'))
    w = wname(c, a.form)
    print(f'{c} {p["title"]}: form {a.form} ready.\n  Guide:   packs/{c}/LAB_GUIDE.md\n  Data:    work/{w}/data/\n  Answers: work/{w}/answers.json  (fill in every field)')
    if p['engine'] == 'kusto':
        try: load_kusto(c, a.form, p)
        except SystemExit as e: print('  (KQL emulator not ready:', e, ')  You can still use: kr sql')
    if nh: print('\nNo hints: Final Practical conditions. Work on your own and keep your own time. check shows only what is missing; submit shows met or not met per check, with no feedback and no hints.')
# ---------- SQL (SQLite) ----------
def connect(st):
    con = sqlite3.connect(':memory:')
    for f in sorted(glob.glob(os.path.join(wdir(st), 'data', '*.csv'))):
        t = os.path.basename(f)[:-4]
        with open(f, newline='') as fh:
            rd = csv.reader(fh); cols = next(rd)
            con.execute(f'create table "{t}" (' + ','.join(f'"{c}"' for c in cols) + ')')
            con.executemany(f'insert into "{t}" values (' + ','.join('?' * len(cols)) + ')', rd)
    return con
def show(cols, rows, limit=60):
    if not cols: return print('(no rows)')
    w = [min(48, max([len(str(c))] + [len(str(r[i])) for r in rows[:limit]])) for i, c in enumerate(cols)]
    print(' | '.join(str(c).ljust(w[i]) for i, c in enumerate(cols)))
    for r in rows[:limit]: print(' | '.join(str(v)[:48].ljust(w[i]) for i, v in enumerate(r)))
    print(f'({len(rows)} rows)' + (f', first {limit} shown' if len(rows) > limit else ''))
def cmd_tables(a):
    st = state(); con = connect(st)
    for (t,) in con.execute("select name from sqlite_master where type='table'"):
        n = con.execute(f'select count(*) from "{t}"').fetchone()[0]; cols = [r[1] for r in con.execute(f'pragma table_info("{t}")')]
        print(f'{t} ({n} rows): ' + ', '.join(cols))
def cmd_sql(a):
    st = state(); con = connect(st)
    try: cur = con.execute(a.sql)
    except sqlite3.Error as e: print('SQL error:', e, file=sys.stderr); sys.exit(1)
    if cur.description is None: return print('(statement ran; no rows returned)')
    show([c[0] for c in cur.description], cur.fetchall(), a.limit)
# ---------- KQL (Kusto emulator) ----------
def _post(path, csl, timeout=120):
    req = urllib.request.Request(KUSTO + path, data=json.dumps({'db': DB, 'csl': csl}).encode(), headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors='replace')
        try: msg = json.loads(body)['error']['@message']
        except Exception: msg = body[:600]
        raise RuntimeError(msg)
def kquery(csl):
    res = _post('/v1/rest/query', csl)
    if isinstance(res, dict): t = res['Tables'][0]; return [c['ColumnName'] for c in t['Columns']], t['Rows']
    for f in res:
        if f.get('FrameType') == 'DataTable' and f.get('TableKind') == 'PrimaryResult': return [c['ColumnName'] for c in f['Columns']], f['Rows']
    return [], []
def load_kusto(code, form, p, wait=8):
    t0 = time.time()
    while True:
        try: _post('/v1/rest/mgmt', '.show version'); break
        except Exception:
            if time.time() - t0 > wait: sys.exit('Kusto emulator is not answering on ' + KUSTO + ' (it needs a minute after the workspace starts; run: python3 engine/kr.py start ' + code + ' --form ' + form + ' again)')
            time.sleep(3)
    for t, spec in meta(p, form)['tables'].items():
        _post('/v1/rest/mgmt', f'.drop table {t} ifexists'); _post('/v1/rest/mgmt', f'.create table {t} (' + ', '.join(f'{c}:{ty}' for c, ty in spec['cols']) + ')')
        with open(os.path.join(ROOT, 'packs', code, 'data', form, t + '.csv'), newline='') as f:
            rd = csv.reader(f); next(rd); rows = list(rd)
        for i in range(0, len(rows), 800):
            _post('/v1/rest/mgmt', f'.ingest inline into table {t} <|\n' + '\n'.join(','.join('"' + v.replace('"', '""') + '"' for v in r) for r in rows[i:i + 800]))
        print(f'  {t}: {len(rows)} rows loaded')
def cmd_query(a):
    csl = open(a.file).read() if a.file else a.kql
    if not csl: sys.exit('Give a KQL query or -f file.kql')
    csl = '\n'.join(l for l in csl.splitlines() if not l.strip().startswith('//'))
    try: res = kquery(csl)
    except Exception as e: print('KQL error:', e, file=sys.stderr); sys.exit(1)
    show(*res, limit=a.limit)
# ---------- check / submit ----------
def learner_text(s):
    """Terminal wording for grader statuses. The request and the saved report stay as the grader sent them."""
    if not isinstance(s, str) or not s: return s
    holds = []
    def hold(m):
        holds.append(m.group(0)); return '\x00%d\x00' % (len(holds) - 1)
    keep = re.compile(
        r'SPF and DKIM passed|Pass-down|pass-down|An SPF or DKIM pass|'
        r'Detections pass tests and fire on the scenario data|Detections pass the repository tests|'
        r'\bpassword\w*|\b(?:spf|dkim|dmarc)\s*=\s*(?:pass|fail)\b', re.I)
    s = keep.sub(hold, s)
    def like(src, out):
        if src.isupper(): return out.upper()
        if src[:1].isupper(): return out[:1].upper() + out[1:]
        return out
    s = re.sub(r'pass\s+or\s+fail|pass\s*/\s*fail', lambda m: like(m.group(0), 'met or not met'), s, flags=re.I)
    s = re.sub(r'\bdid\s+not\s+(?:passed|pass)\b', lambda m: like(m.group(0), 'was not met'), s, flags=re.I)
    s = re.sub(r'\bnot\s+(?:passed|pass)\b', lambda m: like(m.group(0), 'not met'), s, flags=re.I)
    s = re.sub(r'\b(?:passed|failed|pass|fail)\b', lambda m: like(m.group(0), 'met' if m.group(0).lower() in ('pass', 'passed') else 'not met'), s, flags=re.I)
    return re.sub(r'\x00(\d+)\x00', lambda m: holds[int(m.group(1))], s)
def learner_view(o):
    if isinstance(o, dict): return {k: learner_view(v) for k, v in o.items()}
    if isinstance(o, list): return [learner_view(v) for v in o]
    if isinstance(o, str): return learner_text(o)
    return o
def _todo(v): return isinstance(v, str) and v.strip().upper().startswith('TODO')
def _has_todo(t):
    if isinstance(t, dict): return any(_has_todo(x) for x in t.values())
    if isinstance(t, list): return any(_has_todo(x) for x in t)
    return _todo(t)
def _num(v):
    if isinstance(v, bool): return False
    if isinstance(v, (int, float)): return True
    try: float(str(v).strip()); return True
    except ValueError: return False
def _generic(v, path, out):
    """No template shape to compare with: flag any TODO key or value, at any depth."""
    if isinstance(v, dict):
        for k, x in v.items():
            if _todo(k): out.append(('MISSING', f'{path}.{k}', 'is a TODO placeholder'))
            else: _generic(x, f'{path}.{k}', out)
    elif isinstance(v, list):
        for i, x in enumerate(v): _generic(x, f'{path}[{i}]', out)
    elif _todo(v): out.append(('MISSING', path, 'is still TODO'))
def _walk(v, t, path, out):
    """Compare an answer with its template, all the way down. out gets (kind, path, why); kind is MISSING or TYPE.
    A template value of TODO must be replaced; prefilled values (settings to correct) may be changed freely."""
    need = _has_todo(t)
    if isinstance(t, dict) and any(_todo(k) for k in t):   # placeholder object {"TODO": "TODO"}: any filled-in object
        if not isinstance(v, dict): return out.append(('MISSING' if v in (None, '', [], {}) else 'TYPE', path, 'should be an object'))
        if not v or all(_todo(k) for k in v): return out.append(('MISSING', path, 'is empty or still TODO'))
        return _generic(v, path, out)
    if isinstance(t, dict):
        if not isinstance(v, dict): return out.append(('MISSING' if v in (None, '', [], {}) else 'TYPE', path, 'should be an object with: ' + ', '.join(t)))
        for k, tv in t.items():
            if k not in v: out.append(('MISSING', f'{path}.{k}', 'is not there'))
            else: _walk(v[k], tv, f'{path}.{k}', out)
        for k in v:
            if k not in t: _generic(v[k], f'{path}.{k}', out)
        return
    if isinstance(t, list):
        if not isinstance(v, list): return out.append(('MISSING' if v in (None, '', {}) else 'TYPE', path, 'should be a list'))
        if not v:
            if need: out.append(('MISSING', path, 'is an empty list'))
            return
        if t:
            for i, x in enumerate(v): _walk(x, t[0], f'{path}[{i}]', out)
        return
    if v is None or (isinstance(v, str) and not v.strip()):
        if need: out.append(('MISSING', path, 'is empty'))
        return
    if _todo(v): return out.append(('MISSING', path, 'is still TODO'))
    if isinstance(t, bool):
        if not (isinstance(v, bool) or str(v).strip().lower() in ('true', 'false', 'yes', 'no')): out.append(('TYPE', path, 'should be true or false'))
    elif isinstance(t, (int, float)):
        if not _num(v): out.append(('TYPE', path, 'should be a number'))
    elif isinstance(t, str):
        if isinstance(v, dict) or isinstance(v, bool): out.append(('TYPE', path, 'should be text'))
        elif isinstance(v, list):
            if not v or any(isinstance(x, (dict, list)) or x is None or (isinstance(x, str) and (not x.strip() or _todo(x))) for x in v): out.append(('MISSING' if need else 'TYPE', path, 'should be text (or a list of filled-in ids)'))
def _rows(st, table):
    f = os.path.join(wdir(st), 'data', table + '.csv')
    if not os.path.exists(f): return 0
    with open(f, newline='') as fh: return max(0, sum(1 for _ in csv.reader(fh)) - 1)
def check_answers(st, p, ans):
    """Preflight for every field: required fields, TODO placeholders, nested objects and lists, types and record counts.
    Returns [(field, status, [(kind, path, why), ...])]."""
    m = meta(p, st['form']); tp = os.path.join(ROOT, 'packs', st['code'], m['template'])
    tmpl = json.load(open(tp)) if os.path.exists(tp) else {}
    res = []
    for f in m['fields']:
        name = f['name']; v = ans.get(name) if isinstance(ans, dict) else None; out = []
        if v in (None, '', [], {}) or _todo(v): out.append(('MISSING', name, 'is empty or still TODO'))
        elif (f['type'] == 'list' and not isinstance(v, list)) or (f['type'] == 'text' and not isinstance(v, str)) or (f['type'] == 'object' and not isinstance(v, dict)):
            out.append(('TYPE', name, f'should be {"a list" if f["type"] == "list" else "text" if f["type"] == "text" else "an object"}'))
        else:
            t = tmpl.get(name, v)
            if f['type'] == 'list' and not isinstance(t, list): t = [t]
            _walk(v, t if t is not None else v, name, out)
            if isinstance(v, list):
                n = int(f.get('min_items') or 0); src = f.get('per_row_of')
                if src: n = max(n, _rows(st, src))
                if n and len(v) < n: out.append(('MISSING', name, f'has {len(v)} record(s); {n} are needed' + (f' (one for each row of {src})' if src else '')))
        res.append((name, 'OK' if not out else ('MISSING' if any(k == 'MISSING' for k, _, _ in out) else 'TYPE'), out, f))
    return res
def cmd_check(a):
    st = state(); p = pack(st['code']); nh = no_hints(a, st)
    try: ans = json.load(open(os.path.join(wdir(st), 'answers.json')))
    except ValueError as e: print('answers.json is not valid JSON:', e, file=sys.stderr); sys.exit(2)
    bad = 0
    for name, status, out, f in check_answers(st, p, ans):
        print(f'  {status:7} {name:24}' + ('' if nh else f' {f["help"]}')); bad += status != 'OK'
        for kind, path, why in out[:6]:
            if path != name or why not in ('is empty or still TODO',): print(f'          {path} {why}')
        if len(out) > 6: print(f'          ... and {len(out) - 6} more in {name}')
    print('\nReady to submit.' if not bad else f'\n{bad} field(s) need work. The grader will mark unfinished fields as not met.')
    if bad: sys.exit(1)
def prior_receipts(course, form, learner):
    out = []
    d = os.path.join(ROOT, 'results')
    if not os.path.isdir(d): return out
    for f in glob.glob(os.path.join(d, '*.json')):
        try: r = json.load(open(f))
        except Exception: continue
        if isinstance(r, dict) and r.get('course') == course and r.get('form') == form and str(r.get('learner', '')).strip().casefold() == str(learner).strip().casefold() and r.get('receipt'):
            out.append(r)
    return out
def cmd_submit(a):
    st = state(); c = st['code']; ans = json.load(open(os.path.join(wdir(st), 'answers.json')))
    body = dict(course=c, form=st['form'], learner=a.learner, answers=ans, only_task=a.task, submitted_at=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    nh = no_hints(a, st)
    if nh: body['no_hints'] = True
    if not practice(st['form']):
        body['prior_receipts'] = prior_receipts(c, st['form'], a.learner)
    if GRADER == 'local':   # staff testing only
        sys.path.insert(0, os.path.join(ROOT, 'grader')); import krgrade; os.environ.setdefault('KEYS_DIR', os.environ.get('KR_LOCAL_KEYS', '')); k = krgrade.load_keys()[(c, st['form'])]; rep = krgrade.grade(k, body)
    else:
        req = urllib.request.Request(GRADER + '/api/grade', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
        try:
            with urllib.request.urlopen(req, timeout=120) as r: rep = json.load(r)
        except urllib.error.HTTPError as e: sys.exit('Grader said: ' + e.read().decode(errors='replace')[:300])
        except Exception as e: sys.exit(f'Could not reach the grader ({e}). It sleeps when idle: wait a minute and try again.')
    if nh and isinstance(rep.get('checks'), list) and any(c.get('hint') or c.get('feedback') for c in rep['checks']):
        sys.exit('The grader sent hints for a no-hints run (it may be an older version). Nothing was saved; tell your instructor.')
    os.makedirs(os.path.join(ROOT, 'results'), exist_ok=True); base = os.path.join(ROOT, 'results', f'{c}-{st["form"]}_score_report')
    json.dump(rep, open(base + '.json', 'w'), indent=1); open(base + '.md', 'w').write(rep.get('report_markdown') or '')
    if not practice(st['form']) and rep.get('attempt') is not None:
        hist = os.path.join(ROOT, 'results', f'{c}-{st["form"]}_{a.learner}_attempt{rep["attempt"]}_score_report')
        json.dump(rep, open(hist + '.json', 'w'), indent=1); open(hist + '.md', 'w').write(rep.get('report_markdown') or '')
    md = rep.get('report_markdown') or ''
    print(learner_text(md) if md else json.dumps(learner_view(rep), indent=1)); print('Saved', os.path.relpath(base, ROOT) + '.md/.json. Download the .md and .json and upload them to the LMS assignment.')
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = ap.add_subparsers(dest='cmd', required=True)
    s.add_parser('list').set_defaults(f=cmd_list)
    x = s.add_parser('start'); x.add_argument('code'); x.add_argument('--form', default='P'); x.add_argument('--reset', action='store_true'); x.add_argument('--no-hints', action='store_true'); x.set_defaults(f=cmd_start)
    s.add_parser('tables').set_defaults(f=cmd_tables)
    x = s.add_parser('sql'); x.add_argument('sql'); x.add_argument('--limit', type=int, default=60); x.set_defaults(f=cmd_sql)
    x = s.add_parser('query'); x.add_argument('kql', nargs='?'); x.add_argument('-f', '--file'); x.add_argument('--limit', type=int, default=60); x.set_defaults(f=cmd_query)
    x = s.add_parser('check'); x.add_argument('--no-hints', action='store_true'); x.set_defaults(f=cmd_check)
    x = s.add_parser('submit'); x.add_argument('--learner', required=True); x.add_argument('--task'); x.add_argument('--no-hints', action='store_true'); x.set_defaults(f=cmd_submit)
    a = ap.parse_args(); a.f(a)
if __name__ == '__main__': main()
