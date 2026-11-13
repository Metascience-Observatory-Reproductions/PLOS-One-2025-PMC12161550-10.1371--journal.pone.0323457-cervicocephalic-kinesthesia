"""Consistency checks on S1 File of PLOS One 2025, e0323457 that need no random-number generator.
Numbers printed here are the ones quoted in README.md."""
import csv
import math
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
COLS = ['HRT_RSF', 'HRT_LSF', 'HRT_FLEXION', 'HRT_EXTENSION', 'BBS', 'NDI']
# Table 2 of the paper: control mean, SD; experimental mean, SD; Cohen's d; 95% CI text; t-value
T2 = {
    'HRT_RSF': (5.49, 1.06, 8.14, 0.42, 2.93, '2.35, 3.0]', 8.45),
    'HRT_LSF': (4.87, 1.38, 7.68, 0.43, 2.27, '2.01, 2.92', 7.32),
    'HRT_FLEXION': (4.77, 0.85, 7.29, 0.70, 3.19, '2.41, 3.56', 9.12),
    'HRT_EXTENSION': (4.15, 0.90, 7.08, 0.50, 3.60, '2.61, 3.77', 10.25),
    'BBS': (55.36, 1.18, 50.53, 4.52, 1.47, '3.12, 6.11', 5.64),
    'NDI': (46.96, 1.84, 43.86, 2.51, 1.36, '1.88, 4.01', 4.79),
}
rows = list(csv.DictReader(open(HERE / 'Raw_Data_Cervicocephalic_Study.csv', encoding='utf-8')))
ctrl = [r for r in rows if r['Group'] == 'Control']
expt = [r for r in rows if r['Group'] == 'Experimental']
X = {c: (np.array([float(r[c]) for r in ctrl]), np.array([float(r[c]) for r in expt])) for c in COLS}
print(f'rows: {len(rows)} ({len(ctrl)} Control, {len(expt)} Experimental); numeric columns: {len(COLS)}')

# 0. the transcription equals the spreadsheet, when the spreadsheet has been downloaded
src = HERE / 'sources' / 'pone.0323457.s001.xlsx'
try:
    import openpyxl
    if src.exists():
        ws = openpyxl.load_workbook(src).active
        sheet = list(ws.iter_rows(values_only=True))[1:]
        same = all(float(r[c]) == float(sheet[i][j]) for i, r in enumerate(rows) for j, c in enumerate(COLS))
        print(f'0. transcription equals sources/pone.0323457.s001.xlsx in all {len(rows) * len(COLS)} numeric cells: {same}')
    else:
        print('0. sources/pone.0323457.s001.xlsx not present; transcription not re-checked')
    import re
    import zipfile
    if src.exists():
        z = zipfile.ZipFile(src)
        app = re.search(r'<Application>([^<]*)', z.read('docProps/app.xml').decode()).group(1)
        a2 = re.search(r'<c r="A2"[^>]*><v>([^<]*)', z.read('xl/worksheets/sheet1.xml').decode()).group(1)
        print(f'   file saved by: {app}; cell A2 is stored as text "{a2}" ({len(a2.replace(".", ""))} significant digits)')
except ImportError:
    print('0. openpyxl not installed; transcription not re-checked')

# 1. Table 2 holds the inputs of the generator calls, not the statistics of the file's values
print('\n1. Table 2 mean +- SD versus the mean and SD of the 30 values in the file')
n_mean = n_sd = 0
for c in COLS:
    m1, s1, m2, s2 = T2[c][:4]
    a, b = X[c]
    for grp, (m, s), v in (('Control', (m1, s1), a), ('Experimental', (m2, s2), b)):
        fm, fs = round(v.mean(), 2), round(v.std(ddof=1), 2)
        n_mean += fm == m
        n_sd += fs == s
        print(f'   {c:14s} {grp:12s} Table 2 {m:6.2f} +- {s:4.2f}   file {v.mean():8.3f} +- {v.std(ddof=1):5.3f}')
print(f'   file mean rounds to the Table 2 mean in {n_mean} of 12 cases; file SD rounds to the Table 2 SD in {n_sd} of 12')

# 2. the paper's t, d and CI from its own printed means and SDs (n = 30 per group) and from the file
print('\n2. t-value, Cohen d and 95% CI of the mean difference: printed, recomputed from Table 2, recomputed from the file')
for c in COLS:
    m1, s1, m2, s2, d_p, ci_p, t_p = T2[c]
    a, b = X[c]
    out = []
    for lab, (ma, sa, mb, sb, na, nb) in (('Table 2', (m1, s1, m2, s2, 30, 30)),
                                          ('file', (a.mean(), a.std(ddof=1), b.mean(), b.std(ddof=1), 30, 30))):
        sp = math.sqrt(((na - 1) * sa ** 2 + (nb - 1) * sb ** 2) / (na + nb - 2))
        se = sp * math.sqrt(1 / na + 1 / nb)
        diff = abs(ma - mb)
        h = stats.t.ppf(0.975, na + nb - 2) * se
        out.append(f'{lab}: t={diff / se:.2f} d={diff / sp:.2f} CI=({diff - h:.2f}, {diff + h:.2f})')
    print(f'   {c:14s} printed: t={t_p} d={d_p} CI=({ci_p})   ' + '   '.join(out))

# 3. value ranges and precision against the instruments described in the paper's Methods
print('\n3. ranges and precision')
bbs = np.concatenate(X['BBS'])
ndi = np.concatenate(X['NDI'])
print(f'   Berg Balance Scale: 14 items scored 0-4, so a whole number from 0 to 56. File: {int((bbs % 1 != 0).sum())} of 60 values '
      f'are not whole numbers; {int((bbs > 56).sum())} exceed 56 (max {bbs.max():.2f}).')
print(f'   Neck Disability Index: "the total score varying from 0 to 50". File: {int((ndi % 1 != 0).sum())} of 60 values are not whole '
      f'numbers; {int((ndi > 50).sum())} exceeds 50 (max {ndi.max():.2f}).')
digs = [len(r[c].replace('.', '').lstrip('0')) for r in rows for c in COLS]
print(f'   significant digits per value: min {min(digs)}, max {max(digs)}; values with 3 decimals or fewer: '
      f'{sum(len(r[c].split(".")[1]) <= 3 for r in rows for c in COLS)} of {len(rows) * len(COLS)}')

# 4. dependence between the six columns inside each group
print('\n4. correlations between columns inside a group (15 pairs per group)')
for grp, rr in (('Control', ctrl), ('Experimental', expt)):
    M = np.array([[float(r[c]) for c in COLS] for r in rr])
    R = np.corrcoef(M.T)
    off = np.abs(R[np.triu_indices(6, 1)])
    print(f'   {grp:12s} max |r| = {off.max():.2f}, median |r| = {np.median(off):.2f}; pairs with p<0.05: '
          f'{sum(stats.pearsonr(M[:, i], M[:, j])[1] < 0.05 for i in range(6) for j in range(i + 1, 6))} of 15')

# 5. statements in the paper's text and tables that disagree with each other
print('\n5. text and table statements (numbers copied from the article)')
print(f'   Methods: age 26.03 +- 3.45, BMI 21.4 +- 2.05. Table 1 group means: age (23.8 + 28.26)/2 = {(23.8 + 28.26) / 2:.2f}; '
      f'BMI (21.4 + 23.6)/2 = {(21.4 + 23.6) / 2:.2f} (the Methods value 21.4 is the Control group mean).')
z = (24 - 23.6) / 2.8
print(f'   Inclusion criterion BMI 18-24 kg/m2; Table 1 Experimental BMI 23.6 +- 2.8 (n=30): if roughly normal, '
      f'{100 * (1 - stats.norm.cdf(z)):.0f}% of the group would lie above 24.')
print('   Results: "Cohen\'s d of 1.36 and 1.47, respectively" for BBS and NDI; Table 2 gives d = 1.47 for BBS and 1.36 for NDI.')
print('   Results: BBS and NDI "p-values <= 0.004" (significant); Discussion/Conclusion: "no significant differences ... in NDI or BBS".')
