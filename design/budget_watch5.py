"""Phase-4 Codex budget watchdog: each agent session may use at most CAP percent of the weekly Codex limit.

Every 60 s: read the rollout files of the phase-4 sessions (ids from logs/P5_<ROLE>_stderr*.log), sum each session's
cost proxy (uncached input + 0.1 cached input + 8 output tokens, differenced within each process run), and read the
account-wide weekly used_percent. A session's share is estimated two ways: the global increase since BASE split in
proportion to the proxies, and the proxy times a rate calibrated on phase 3 (18 points per 9.57M proxy units). The
larger estimate counts. At CAP the session's codex process is killed and logs/P5_<ROLE>.capped blocks restarts.
Exits when the file logs/P5_watch.stop appears.
"""
import glob, json, os, pathlib, re, signal, time

root = pathlib.Path(__file__).resolve().parent.parent
logs = root / 'logs'
CAP, BASE, RATE = 4.0, 40.0, 18 / 9.57e6
GLOBAL_STOP = 59.5  # Justin: all phase-5 Codex usage <= 20% of the weekly limit, from 40%
CAPS = {'TA': 7.3, 'TB': 7.6, 'IN': 1.9, 'VE': 6.2}
sessions_dir = pathlib.Path.home() / '.codex/sessions'


def session_id(role):
    for f in sorted(logs.glob(f'P5_{role}_stderr*.log')):
        m = re.search(r'session id: ([0-9a-f-]{36})', f.read_text(errors='ignore')[:4000])
        if m:
            return m.group(1)


def scan(sid):
    proxy, last_pct, last_ts = 0.0, None, ''
    for f in glob.glob(str(sessions_dir / f'**/rollout-*{sid}.jsonl'), recursive=True):
        prev = None
        for line in open(f, errors='ignore'):
            if '"token_count"' not in line:
                continue
            try:
                p = json.loads(line)['payload']
                ts = json.loads(line).get('timestamp', '')
            except Exception:
                continue
            tt = ((p.get('info') or {}).get('total_token_usage') or {})
            cur = (tt.get('input_tokens', 0), tt.get('cached_input_tokens', 0), tt.get('output_tokens', 0))
            if prev is None or cur[0] < prev[0]:
                prev = (0, 0, 0)
            d = [c - q for c, q in zip(cur, prev)]
            proxy += (d[0] - d[1]) + 0.1 * d[1] + 8 * d[2]
            prev = cur
            pr = ((p.get('rate_limits') or {}).get('primary') or {})
            if pr.get('used_percent') is not None and ts >= last_ts:
                last_pct, last_ts = pr['used_percent'], ts
    return proxy, last_pct, last_ts


while not (logs / 'P5_watch.stop').exists():
    rows, glob_pct, glob_ts = {}, None, ''
    for role in ('TA', 'TB', 'IN', 'VE'):
        sid = session_id(role)
        if sid:
            proxy, pct, ts = scan(sid)
            rows[role] = [sid, proxy]
            if pct is not None and ts >= glob_ts:
                glob_pct, glob_ts = pct, ts
    total = sum(r[1] for r in rows.values()) or 1.0
    line = [time.strftime('%F %T'), f'global={glob_pct}']
    for role, (sid, proxy) in rows.items():
        share = (glob_pct - BASE) * proxy / total if glob_pct is not None else 0.0
        est = max(share, proxy * RATE)
        line.append(f'{role}={est:.2f}%')
        capped = logs / f'P5_{role}.capped'
        over_global = glob_pct is not None and glob_pct >= GLOBAL_STOP
        if (est >= CAPS.get(role, CAP) or over_global) and not capped.exists():
            capped.write_text(f'capped at est {est:.2f}% {time.ctime()}\n')
            pidf = logs / f'P5_{role}.pid'
            if pidf.exists():
                try:
                    os.kill(int(pidf.read_text()), signal.SIGTERM)
                except Exception:
                    pass
            with open(logs / 'status.log', 'a') as fh:
                fh.write(f'P5 CAP {role} est={est:.2f}% global={glob_pct} {time.strftime("%F %T")}\n')
    with open(logs / 'budget5.log', 'a') as fh:
        fh.write(' '.join(line) + '\n')
    time.sleep(60)
