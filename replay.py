"""Regenerate the values in S1 File (Raw_Data_Cervicocephalic_Study.xlsx) of PLOS One 2025, e0323457,
with NumPy's legacy Mersenne Twister, and compare every cell.

One program, one seed: RandomState(42); 146 normal draws that the file does not show; the six
columns of the Control group (30 values each, mean and SD as in the paper's Table 2); 142 more
normal draws that the file does not show; the six columns of the Experimental group.

The file stores each value with 16 significant digits, so a value counts as reproduced when it
equals the generated value written with 16 significant digits (`%.16g`). compare.csv also lists the
exact generated value and the difference (published - generated, at most one unit in the last
place).

Writes compare.csv; prints a summary ending in "N of N ..."; exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COLUMNS = ['HRT_RSF', 'HRT_LSF', 'HRT_FLEXION', 'HRT_EXTENSION', 'BBS', 'NDI']
# (mean, sd) per column, copied from the paper's Table 2 ("Mean ± SD")
CONTROL = [(5.49, 1.06), (4.87, 1.38), (4.77, 0.85), (4.15, 0.90), (55.36, 1.18), (46.96, 1.84)]
EXPERIMENTAL = [(8.14, 0.42), (7.68, 0.43), (7.29, 0.70), (7.08, 0.50), (50.53, 4.52), (43.86, 2.51)]
N = 30

rng = np.random.RandomState(42)
rng.standard_normal(146)            # stream positions 0-145: not visible in the file
generated = {}
for name, (mean, sd) in zip(COLUMNS, CONTROL):
    generated[('Control', name)] = rng.normal(mean, sd, N)           # positions 146-325
rng.standard_normal(142)            # stream positions 326-467: not visible in the file
for name, (mean, sd) in zip(COLUMNS, EXPERIMENTAL):
    generated[('Experimental', name)] = rng.normal(mean, sd, N)      # positions 468-647

rows = list(csv.DictReader(open(HERE / 'Raw_Data_Cervicocephalic_Study.csv', encoding='utf-8')))
assert len(rows) == 2 * N
header = ['Row', 'Group']
for c in COLUMNS:
    header += [f'{c}_published', f'{c}_generated', f'{c}_diff']

out, n_ok, n_bit, n, worst = [], 0, 0, 0, 0.0
idx = {'Control': 0, 'Experimental': 0}
for r in rows:
    grp = r['Group']
    k = idx[grp]
    idx[grp] += 1
    line = {'Row': r['Row'], 'Group': grp}
    for c in COLUMNS:
        pub = float(r[c])
        gen = float(generated[(grp, c)][k])
        d = pub - gen
        n += 1
        n_ok += pub == float(f'{gen:.16g}')
        n_bit += d == 0
        worst = max(worst, abs(d) / abs(gen))
        line[f'{c}_published'] = r[c]
        line[f'{c}_generated'] = repr(gen)
        line[f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
    out.append(line)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, header)
    w.writeheader()
    w.writerows(out)

by_digits = {k: sum(float(r[f'{c}_published']) == float(f'{float(r[f"{c}_generated"]):.{k}g}') for r in out for c in COLUMNS)
             for k in (15, 16, 17)}
print('cells equal to the generated value written with 15, 16 and 17 significant digits: '
      + ', '.join(f'{k}: {v}' for k, v in by_digits.items()))
print(f'{n_bit} of {n} cells are bit-identical to the generated value; the other {n - n_bit} differ by one '
      f'unit in the last place (largest relative difference {worst:.1e}).')
print(f'\n{n_ok} of {n} cells reproduced (equal to the generated value written with 16 significant digits).')
sys.exit(0 if n_ok == n else 1)
