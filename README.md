# Reproducing data in "Estimation of cervicocephalic kinesthetic perception and its correlation with fall risk in adults with diabetes and without diabetes experiencing cervical pain: A comparative study" with a random number generator

## Summary

- All 360 numeric cells of the paper's supplementary data file (S1 File, "Raw_Data_Cervicocephalic_Study": 60 participants, 6 measures) are reproduced by one NumPy program: `RandomState(42)` and one `normal(mean, sd, 30)` call per measure and group.
- The means and SDs passed to the generator are the ones printed in the paper's Table 2, not the statistics of the file's values (after rounding, 1 of 12 file means and 0 of 12 file SDs equal Table 2).
- The paper presents the file as raw data from examined participants and does not say the values were simulated.
- Several reported statistics (t, Cohen's d, confidence intervals) follow neither from Table 2 nor from the file, and 13 file values lie outside the score range of their instrument.

## Paper

Shilpi Anand, Divya Aggarwal, Sahar Zaidi, Himani Kaushik, Irshad Ahmad, Debjani Mukherjee, Ghada Mohammed Koura, Emadeldin Mohammed Mukhtar, Nasrin Mansuri, Fuzail Ahmad, Ravi Shankar Reddy, Muhammad Sufyan (2025). "Estimation of cervicocephalic kinesthetic perception and its correlation with fall risk in adults with diabetes and without diabetes experiencing cervical pain: A comparative study". *PLOS One* 20(6): e0323457. DOI: [10.1371/journal.pone.0323457](https://doi.org/10.1371/journal.pone.0323457). Europe PMC: [PMC12161550](https://europepmc.org/article/PMC/PMC12161550).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The paper compares 30 adults with type 2 diabetes and cervical pain (experimental group) with 30 adults without diabetes and with cervical pain (control group) on the Head Repositioning Test (HRT: right and left side flexion, flexion, extension), the Berg Balance Scale (BBS) and the Neck Disability Index (NDI). It states "Sixty individuals, consisting of both genders, met the inclusion criteria" and "Data analysis was executed using SPSS 21.0 software and managed within an Excel spreadsheet" (both Methodology). The supporting file is listed as "S1 File Raw_Data_Cervicocephalic_Study." and the Data Availability statement reads "All relevant data are within the paper and its Supporting information files." Table 2 is captioned "Descriptive Analysis of Variables of Control and Experimental Group." and gives "Mean ± SD". No sentence mentions simulated, synthetic or generated values; the only mention of randomness is "lack of randomization" (Limitations & future suggestions).

The file has one sheet and 60 rows (rows 2-31 "Control", 32-61 "Experimental") with the columns HRT_RSF, HRT_LSF, HRT_FLEXION, HRT_EXTENSION, BBS, NDI and Group, and no participant identifier. `Raw_Data_Cervicocephalic_Study.csv` is its transcription (`Row` = spreadsheet row).

## Finding

The recipe, in Python. The two `standard_normal` calls stand for stream positions that the file does not show.

```python
import numpy as np
rng = np.random.RandomState(42)
rng.standard_normal(146)                        # not in the file
for mean, sd in [(5.49, 1.06), (4.87, 1.38), (4.77, 0.85), (4.15, 0.90), (55.36, 1.18), (46.96, 1.84)]:
    control_column = rng.normal(mean, sd, 30)   # HRT_RSF, HRT_LSF, HRT_FLEXION, HRT_EXTENSION, BBS, NDI
rng.standard_normal(142)                        # not in the file
for mean, sd in [(8.14, 0.42), (7.68, 0.43), (7.29, 0.70), (7.08, 0.50), (50.53, 4.52), (43.86, 2.51)]:
    experimental_column = rng.normal(mean, sd, 30)
```

- Each column is a normal draw with the mean and SD that Table 2 prints for that measure and group, taken in the table's row order, Control group first. One seed, drawn in order.
- No value is rounded: every cell has 13-16 significant digits.
- The file stores numbers with 16 significant digits, so a cell counts as reproduced when it equals the generated value written with 16 digits. 282 of 360 cells are bit-identical to the generated value; the other 78 differ by one unit in the last place. Written with 15 digits 45 cells match, with 17 digits 282.

`python replay.py` ends with:

```
360 of 360 cells reproduced (equal to the generated value written with 16 significant digits).
```

It writes `compare.csv` (`published`, exact `generated` and `diff` per cell).

## Published vs generated values

Four of the six measures; the first three rows and the last row of each group, to 10 significant digits. All cells are in `compare.csv`.

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Group</th><th colspan="2">HRT_RSF</th><th colspan="2">HRT_LSF</th><th colspan="2">BBS</th><th colspan="2">NDI</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>Control</td><td>4.178832246</td><td>4.178832246</td><td>4.887942611</td><td>4.887942611</td><td>57.28624534</td><td>57.28624534</td><td>48.61526377</td><td>48.61526377</td></tr>
<tr><td>3</td><td>Control</td><td>4.09031599</td><td>4.09031599</td><td>6.875877026</td><td>6.875877026</td><td>53.67243317</td><td>53.67243317</td><td>47.52543112</td><td>47.52543112</td></tr>
<tr><td>4</td><td>Control</td><td>6.04325806</td><td>6.04325806</td><td>4.50477357</td><td>4.50477357</td><td>54.84074751</td><td>54.84074751</td><td>48.4556663</td><td>48.4556663</td></tr>
<tr><td>31</td><td>Control</td><td>6.366814244</td><td>6.366814244</td><td>3.575801445</td><td>3.575801445</td><td>54.54236668</td><td>54.54236668</td><td>44.72589295</td><td>44.72589295</td></tr>
<tr><td>32</td><td>Experimental</td><td>7.917189518</td><td>7.917189518</td><td>7.303484151</td><td>7.303484151</td><td>54.28311789</td><td>54.28311789</td><td>45.06733317</td><td>45.06733317</td></tr>
<tr><td>33</td><td>Experimental</td><td>7.898156339</td><td>7.898156339</td><td>7.085396116</td><td>7.085396116</td><td>46.66050111</td><td>46.66050111</td><td>44.4219489</td><td>44.4219489</td></tr>
<tr><td>34</td><td>Experimental</td><td>8.024478287</td><td>8.024478287</td><td>8.078256345</td><td>8.078256345</td><td>50.85347939</td><td>50.85347939</td><td>41.87590912</td><td>41.87590912</td></tr>
<tr><td>61</td><td>Experimental</td><td>8.060057755</td><td>8.060057755</td><td>7.700676527</td><td>7.700676527</td><td>53.81046514</td><td>53.81046514</td><td>43.72371989</td><td>43.72371989</td></tr>
</table>


## Supporting observations

`python checks.py` prints all of these.

1. **Table 2 holds the generator inputs.** Control HRT_RSF is 5.49 ± 1.06 in Table 2, while the 30 values in the file have mean 5.586 and SD 0.927. Across the 12 group-by-measure cells, 1 file mean and 0 file SDs round to the printed values.
2. **Reported t, d and CI do not follow.** For HRT_RSF Table 2 reports t = 8.45, d = 2.93 and CI "2.35, 3.0]". The table's own means and SDs with n = 30 per group give t = 12.73, d = 3.29, CI (2.23, 3.07); the file gives t = 13.28, d = 3.43, CI (2.17, 2.95). The other measures also differ (printed t 7.32, 9.12, 10.25, 5.64, 4.79; from the file 10.63, 10.19, 14.54, 4.96, 6.81).
3. **Values outside the instrument's range.** The BBS is a "14-item scale" in which "the performance of each test is graded on a scale from 0 (unable) to 4 (independent)", so whole numbers 0-56; all 60 file values are non-integers and 12 exceed 56 (maximum 61.58). The NDI has "the total score varying from 0 to 50"; all 60 values are non-integers and one exceeds 50 (50.81).
4. **Independent columns.** Within each group the six measures are nearly uncorrelated (largest |r| 0.37 Control, 0.41 Experimental; 1 of 15 pairs per group with p < 0.05).
5. **Text and tables disagree.**
   - The abstract gives BMI 21.4 ± 2.05; Table 1 gives 21.4 ± 2.3 (Control) and 23.6 ± 2.8 (Experimental), average 22.5. The abstract age 26.03 equals the average of Table 1's two group ages.
   - The inclusion criterion is "a normal body mass index (BMI) ranging between 18 and 24 kg/m²"; if the Experimental BMI is roughly normal, 44% of that group would lie above 24.
   - The Results say BBS and NDI have "moderate effect sizes (Cohen’s d of 1.36 and 1.47, respectively) and p-values ≤ 0.004"; Table 2 gives d = 1.47 for BBS and 1.36 for NDI. The Conclusion says "no significant differences were found in Neck Disability Index (NDI) or BBS scores".
   - The Results mention "substantial improvements in the experimental group" and "the experimental intervention", but the design is "cross-sectional".

## Not explained

- **146 and 142 stream positions.** Positions 0-145 precede the first Control column and 326-467 lie between the groups. They could be the Table 1 variables (age, height, weight, BMI; not in the file), other draws, or discarded draws; none was tested.
- **How Table 2's t, d and CI were obtained** (check 2), and its p-values (0.001-0.004), which the paper gives only as rounded bounds.
- **Why the file holds 16 significant digits** (the workbook's XML holds 17 and was saved by Microsoft Excel for Mac). No explanation is verified.

## Open checks

- No earlier version of this work (thesis, preprint, conference paper) was searched for.
- The article's figures were not compared with the file; they show the test setups, not data.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the values entered the paper.

## Related reproductions

Ravi Shankar Reddy, and in most cases Ghada Mohammed Koura, Debjani Mukherjee or Irshad Ahmad, are authors of this paper and of each paper below, all with a King Khalid University (Abha) affiliation. The screen flagged a `numpy_legacy:normal:even` stream (seed 0 or 42) in each; the link is the generator family and the authors, not a shared stream.

- Related flagged paper (no reproduction repo yet): Alkhamis et al. (2025), Journal of Orthopaedic Surgery and Research 20, [10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared authors Ghada Mohammed Koura, Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): ALMohiza et al. (2025), Journal of Orthopaedic Surgery and Research 20, [10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6); shared authors Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Alqahtani et al. (2025), Journal of Orthopaedic Surgery and Research 20, [10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x); shared authors Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. (2024), PLOS ONE 19, [10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared authors Ravi Shankar Reddy, Ghada Mohammed Koura, Debjani Mukherjee.
- Related flagged paper (no reproduction repo yet): Kandakurti et al. (2025), Frontiers in Bioengineering and Biotechnology 13, [10.3389/fbioe.2025.1622679](https://doi.org/10.3389/fbioe.2025.1622679); shared authors Ravi Shankar Reddy, Ghada M. Koura, Debjani Mukherjee.
- Related flagged paper (no reproduction repo yet): Koura et al. (2026), Frontiers in Medicine 13, [10.3389/fmed.2026.1760680](https://doi.org/10.3389/fmed.2026.1760680); shared authors Ghada Mohamed Koura, Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Kardm et al. (2025), Frontiers in Aging Neuroscience 17, [10.3389/fnagi.2025.1615399](https://doi.org/10.3389/fnagi.2025.1615399); shared authors Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. (2025), Frontiers in Aging Neuroscience 17, [10.3389/fnagi.2025.1656854](https://doi.org/10.3389/fnagi.2025.1656854); shared authors Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Reddy et al. (2025), Frontiers in Neurology 16, [10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778); shared authors Ravi Shankar Reddy, Irshad Ahmad.
- Related flagged paper (no reproduction repo yet): Koura et al. (2025), Frontiers in Pediatrics 13, [10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125); shared authors Ghada Koura, Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis et al. (2025), Frontiers in Psychiatry 16, [10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared authors Ghada Koura, Debjani Mukherjee, Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Reddy et al. (2024), Frontiers in Public Health 12, [10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared authors Ravi Shankar Reddy, Ghada M. Koura, Debjani Mukherjee.
- Related flagged paper (no reproduction repo yet): Alshahrani et al. (2025), Frontiers in Public Health 13, [10.3389/fpubh.2025.1497079](https://doi.org/10.3389/fpubh.2025.1497079); shared authors Ravi Shankar Reddy.
- Related flagged paper (no reproduction repo yet): Reddy et al. (2024), PeerJ 12, [10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630); shared authors Ravi Shankar Reddy, Ghada Mohamed Koura, Debjani Mukherjee.
- Related flagged paper (no reproduction repo yet): Reddy et al. (2025), PeerJ 13, [10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372); shared authors Ravi Shankar Reddy, Ghada Mohamed Koura, Debjani Mukherjee.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

## Technical notes

- Generator `numpy_legacy:normal:even`: NumPy's legacy `RandomState` (Mersenne Twister, seed 42) with its polar-method normal draws, which come in pairs. 146 and 142 are even, so the pair alignment is the same in both groups.
- `normal(mean, sd, 30)` is `mean + sd * z` for 30 standard normal draws `z`. Control blocks (stream positions): HRT_RSF 146-175, HRT_LSF 176-205, HRT_FLEXION 206-235, HRT_EXTENSION 236-265, BBS 266-295, NDI 296-325. Experimental: 468-497, 498-527, 528-557, 558-587, 588-617, 618-647.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_RSF' | `np.random.seed(42)`, then `np.random.normal(5.49, 1.06, 176)` | — | 146–175 | 30 of 30 |
| F1B2 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_RSF' | `np.random.seed(42)`, then `np.random.normal(8.14, 0.42, 498)` | — | 468–497 | 30 of 30 |
| F1B3 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_LSF' | `np.random.seed(42)`, then `np.random.normal(4.87, 1.38, 206)` | — | 176–205 | 30 of 30 |
| F1B4 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_LSF' | `np.random.seed(42)`, then `np.random.normal(7.68, 0.43, 528)` | — | 498–527 | 30 of 30 |
| F1B5 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_FLEXION' | `np.random.seed(42)`, then `np.random.normal(4.77, 0.85, 236)` | — | 206–235 | 30 of 30 |
| F1B6 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_FLEXION' | `np.random.seed(42)`, then `np.random.normal(7.29, 0.7, 558)` | — | 528–557 | 30 of 30 |
| F1B7 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_EXTENSION' | `np.random.seed(42)`, then `np.random.normal(4.15, 0.9, 266)` | — | 236–265 | 30 of 30 |
| F1B8 | pone.0323457.s001.xlsx [Sheet1], column 'HRT_EXTENSION' | `np.random.seed(42)`, then `np.random.normal(7.08, 0.5, 588)` | — | 558–587 | 30 of 30 |
| F1B9 | pone.0323457.s001.xlsx [Sheet1], column 'BBS' | `np.random.seed(42)`, then `np.random.normal(55.36, 1.18, 296)` | — | 266–295 | 30 of 30 |
| F1B10 | pone.0323457.s001.xlsx [Sheet1], column 'BBS' | `np.random.seed(42)`, then `np.random.normal(50.53, 4.52, 618)` | — | 588–617 | 30 of 30 |
| F1B11 | pone.0323457.s001.xlsx [Sheet1], column 'NDI' | `np.random.seed(42)`, then `np.random.normal(46.96, 1.84, 326)` | — | 296–325 | 30 of 30 |
| F1B12 | pone.0323457.s001.xlsx [Sheet1], column 'NDI' | `np.random.seed(42)`, then `np.random.normal(43.86, 2.51, 648)` | — | 618–647 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Raw_Data_Cervicocephalic_Study.csv` | the published values (S1 File), transcribed; `Row` is the spreadsheet row |
| `replay.py` | regenerates every value with NumPy only, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated and difference for every cell |
| `checks.py` | the consistency checks above (needs SciPy) |
| `requirements.txt` | `numpy`, `scipy` |
| `.gitignore` | keeps `sources/` (the downloaded S1 File) out of the repository |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This study was funded by the Deanship of Scientific Research, King Khalid University [CL/CO/E/2 to IA]."
