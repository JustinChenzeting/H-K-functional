#!/bin/bash
# Use the project environment. All writes, including plotting caches, stay under experiments.
set -euo pipefail
case "${1:---full}" in
  --fast|fast) mode=fast ;;
  --full|full) mode=full ;;
  *) echo 'Usage: experiments/run_all.sh [--fast|--full]' >&2; exit 2 ;;
esac
if [[ $# -gt 1 ]]; then echo 'Expected at most one mode argument' >&2; exit 2; fi
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"
export PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 MPLBACKEND=Agg
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
export MPLCONFIGDIR="$root/experiments/.mplcache"
python="$root/.venv/bin/python"
dir="$root/experiments/run_logs/$mode"
mkdir -p "$dir" "$MPLCONFIGDIR"
# Each complete run replaces its own manifest; partial runs retain their status.
exec "$python" - "$mode" "$dir" <<'PY'
import csv
import os
from pathlib import Path
import platform
import subprocess
import sys
from time import perf_counter

import matplotlib
import mpmath
import numpy
import scipy
import sympy

mode, out = sys.argv[1], Path(sys.argv[2])
start = perf_counter()
programs = ['pilot_dimer', 'dimer_algebra', 'dimer_grid', 'dimer_fock',
            'lattices', 'continuum', 'blob_bounds', 'finite_order', 'superexchange',
            'theory_checks', 'fragment_lattice', 'fragment_precision', 'fragment_claims',
            'fragment_continuum', 'fragment_profile', 'fragment_leading', 'fragment_scaling',
            'purity_gap', 'purity_connected', 'purity_hubbard', 'purity_shells', 'paper_figures']
if mode == 'fast':
    programs = ['pilot_dimer', 'blob_bounds', 'theory_checks', 'purity_gap',
                'purity_connected', 'purity_hubbard']
env = os.environ.copy()
env['HK_RUN_MODE'] = mode
print(f'{mode} run ({len(programs)} scripts), Python {platform.python_version()}, {platform.machine()}, '
      f'NumPy {numpy.__version__}, SciPy {scipy.__version__}, SymPy {sympy.__version__}, '
      f'mpmath {mpmath.__version__}, Matplotlib {matplotlib.__version__}', flush=True)
with (out / 'timing.csv').open('w', newline='') as table:
    writer = csv.writer(table)
    writer.writerow(['script', 'seconds', 'exit_status'])
    for name in programs:
        path = Path('experiments') / (name + '.py')
        tick = perf_counter()
        with (out / (name + '.log')).open('w') as log:
            run = subprocess.run([sys.executable, '-u', str(path)], stdout=log,
                                 stderr=subprocess.STDOUT, env=env)
        sec = perf_counter() - tick
        writer.writerow([name, f'{sec:.3f}', run.returncode])
        table.flush()
        print(f'{name:<24} {sec:8.2f} s   {run.returncode}', flush=True)
        if run.returncode:
            print((out/(name+'.log')).read_text()[-5000:], file=sys.stderr)
            sys.exit(run.returncode)
    total = perf_counter() - start
    writer.writerow(['TOTAL', f'{total:.3f}', 0])
    print(f'{mode} complete: {len(programs)} scripts in {total:.3f} s', flush=True)
PY
