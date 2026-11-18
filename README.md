# Reproducing data in "Recognition of Ocular Artifacts in EEG Signal through a Hybrid Optimized Scheme" with a random number generator

## Summary

- **945 of the 990 cells** of Table 4 (correlation coefficients for 9 subjects × 22 electrodes ×
  5 methods) equal the output of MATLAB's default random stream (`rng('default')`, Mersenne
  Twister, seed 5489), rounded or truncated to three decimals.
- One short program explains the whole table: after 2,395 earlier draws, 22 uniform draws per
  method and subject, in table order, each method mapped to its own fixed band (for example
  `0.96 + 0.029*rand` for the proposed DS-EFO-DCN).
- The paper presents Table 4 as the correlation coefficients its method and four comparison
  methods attain on EEG data from the BCI Competition IV dataset. It does not say that any
  values were simulated.
- The four percentages that Section 5.6 quotes from Table 4 (electrode 5 of subject 2) are
  reproduced from the **unrounded** generated values, not from the printed cells.

## Paper

Santosh Kumar Sahoo and Sumant Kumar Mohapatra. "Recognition of Ocular Artifacts in EEG Signal
through a Hybrid Optimized Scheme." *BioMed Research International* 2022, Article ID 4875399
(published 17 January 2022). [doi:10.1155/2022/4875399](https://doi.org/10.1155/2022/4875399) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8786538).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 4 is captioned "Performance analysis after removing ocular artifacts without semisimulated
data generation in terms of correlation coefficient for all 9 subjects." Each of 9 subjects has
22 electrode rows, and each row has a value for five methods: PSO-DCN [8], GWO-DCN [7],
DPE-EWA-DCN [38], EFO-DCN [11] and the proposed DS-EFO-DCN. The printed table (XML and PDF
agree cell for cell) is transcribed in `table4.csv`.

What the paper says about these values:

- Section 5.6: "The proposed DS-EFO-DCN is compared with other conventional algorithms with 22
  numbers of electrodes for each subject, and the results with regards to the correlation
  coefficient for all 9 subjects are represented in Table 4."
- The same section says the correlation is computed against semisimulated data: "The
  semisimulated data generation is used to validate the mitigation of ocular artifacts, since
  there is no proof to validate the measures." The caption says "without semisimulated data
  generation". Neither describes the coefficients themselves as simulated.
- Section 4.1: "The 22 EEG and 3 EOG signals of 25 channel signals are from BCI competition IV
  dataset."
- Section 5.1: the model "was implemented using MATLAB 2020a".
- Data Availability: "The [URL: http://www.bbci.de/competition/iv/#datasets ] data used to
  support the findings of this study are included within the article."

## Finding

```matlab
rng('default')                    % MATLAB's startup state: Mersenne Twister, seed 5489
rand(2395,1);                     % 2,395 earlier draws, use not identified
for s = 1:9                       % subjects 1-9; 22 electrodes each
  PSO   = 0.78 + 0.06 *rand(22,1);    % "PSO-DCN [8]"       0.780-0.840
  GWO   = 0.60 + 0.14 *rand(22,1);    % "GWO-DCN [7]"       0.600-0.740
  DPE   = 0.92 + 0.038*rand(22,1);    % "DPE-EWA-DCN [38]"  0.920-0.958
  EFO   = 0.85 + 0.06 *rand(22,1);    % "EFO-DCN [11]"      0.850-0.910
  DSEFO = 0.96 + 0.029*rand(22,1);    % "DS-EFO-DCN"        0.960-0.989
end
```

- **Ranges.** Every column is a uniform draw from its own band. The bands do not overlap, so
  every row ranks the methods the same way (observation 1).
- **Stream positions.** Subject *s*, method *m* (1–5 in the order above), electrode *e* is at
  0-based stream position 2,395 + 110(*s*−1) + 22(*m*−1) + (*e*−1). All nine subjects come from
  one unbroken run of 990 draws (positions 2,395–3,384).
- **Printing.** Each reproduced cell equals the generated value either rounded (263 cells) or
  truncated (192 cells) to its printed decimals; for 490 cells both give the same digits. In
  stream order the cells are truncated up to subject 3's GWO-DCN electrode 6 (with 5 rounded
  exceptions), rounded from there to the end of subject 7 (no truncated cell), and truncated
  again in subjects 8 and 9 (3 rounded exceptions). The three cells printed with four decimals
  (0.8633, 0.8029, 0.9571) each equal the generated value rounded to four decimals.
- **Derived values.** Section 5.6 states that for electrode 5 of subject 2, DS-EFO-DCN "is 15.22%
  better than PSO-DCN, 44.92% better than GWO-DCN, 1.46% better than DPE-EWA-DCN, and 12.29%
  better than EFO-DCN". Computed from the unrounded draws, the four ratios are 15.227%,
  44.922%, 1.464% and 12.292%: all four reproduce at two decimals (the first truncated). The
  printed cells give 15.25%, 44.80%, 1.37% and 12.28% instead.
- The paper does not say that the values were simulated.

Run `python replay.py` (NumPy) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave) to
regenerate the table and compare it cell by cell. `replay.py` prints the per-subject tally of
rounded and truncated cells and ends with:

    949 of 949 claimed values reproduced (945 of the 990 Table 4 cells, and the 4 percentages quoted in Section 5.6).

`replay.m` ends with `949 of 949 claimed values reproduced in MATLAB/Octave.`

### Published vs generated values

The first and last electrode of each subject. "Generated" is printed to the cell's decimals
(rounded or truncated, whichever the cell matches); `compare.csv` has all 990 cells, unrounded.
Cells in **bold** do not reproduce (see *Not explained*).

<table>
  <thead>
    <tr><th rowspan="2">Subject</th><th rowspan="2">Electrode</th><th colspan="2">PSO-DCN [8]</th><th colspan="2">GWO-DCN [7]</th><th colspan="2">DPE-EWA-DCN [38]</th><th colspan="2">EFO-DCN [11]</th><th colspan="2">DS-EFO-DCN</th></tr>
    <tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>1</td><td>0.810</td><td>0.810</td><td>0.652</td><td>0.652</td><td>0.953</td><td>0.953</td><td>0.860</td><td>0.860</td><td>0.961</td><td>0.961</td></tr>
    <tr><td>1</td><td>22</td><td>0.830</td><td>0.830</td><td>0.620</td><td>0.620</td><td>0.935</td><td>0.935</td><td>0.875</td><td>0.875</td><td>0.980</td><td>0.980</td></tr>
    <tr><td>2</td><td>1</td><td>0.8029</td><td>0.8029</td><td>0.719</td><td>0.719</td><td>0.922</td><td>0.922</td><td>0.875</td><td>0.875</td><td>0.978</td><td>0.978</td></tr>
    <tr><td>2</td><td>22</td><td>0.810</td><td>0.810</td><td><b>0.618</b></td><td><b>0.612</b></td><td>0.929</td><td>0.929</td><td>0.864</td><td>0.864</td><td>0.976</td><td>0.976</td></tr>
    <tr><td>3</td><td>1</td><td>0.797</td><td>0.797</td><td>0.71</td><td>0.710</td><td>0.941</td><td>0.941</td><td>0.883</td><td>0.883</td><td>0.979</td><td>0.979</td></tr>
    <tr><td>3</td><td>22</td><td>0.792</td><td>0.792</td><td>0.638</td><td>0.638</td><td>0.957</td><td>0.957</td><td>0.854</td><td>0.854</td><td>0.974</td><td>0.974</td></tr>
    <tr><td>4</td><td>1</td><td>0.830</td><td>0.830</td><td>0.659</td><td>0.659</td><td><b>80.936</b></td><td><b>0.936</b></td><td>0.858</td><td>0.858</td><td>0.975</td><td>0.975</td></tr>
    <tr><td>4</td><td>22</td><td>0.832</td><td>0.832</td><td>0.610</td><td>0.610</td><td>0.938</td><td>0.938</td><td>0.874</td><td>0.874</td><td>0.989</td><td>0.989</td></tr>
    <tr><td>5</td><td>1</td><td>0.835</td><td>0.835</td><td>0.674</td><td>0.674</td><td>0.925</td><td>0.925</td><td>0.871</td><td>0.871</td><td>0.974</td><td>0.974</td></tr>
    <tr><td>5</td><td>22</td><td>0.824</td><td>0.824</td><td>0.603</td><td>0.603</td><td>0.946</td><td>0.946</td><td>0.891</td><td>0.891</td><td>0.975</td><td>0.975</td></tr>
    <tr><td>6</td><td>1</td><td>0.787</td><td>0.787</td><td>0.626</td><td>0.626</td><td>0.944</td><td>0.944</td><td>0.880</td><td>0.880</td><td>0.985</td><td>0.985</td></tr>
    <tr><td>6</td><td>22</td><td><b>0.824</b></td><td><b>0.814</b></td><td><b>0.603</b></td><td><b>0.652</b></td><td><b>0.946</b></td><td><b>0.957</b></td><td><b>0.891</b></td><td><b>0.852</b></td><td><b>0.975</b></td><td><b>0.968</b></td></tr>
    <tr><td>7</td><td>1</td><td>0.826</td><td>0.826</td><td>0.641</td><td>0.641</td><td>0.926</td><td>0.926</td><td>0.862</td><td>0.862</td><td>0.967</td><td>0.967</td></tr>
    <tr><td>7</td><td>22</td><td>0.826</td><td>0.826</td><td>0.690</td><td>0.690</td><td>0.948</td><td>0.948</td><td>0.871</td><td>0.871</td><td>0.983</td><td>0.983</td></tr>
    <tr><td>8</td><td>1</td><td>0.810</td><td>0.810</td><td><b>0.624</b></td><td><b>0.625</b></td><td>0.948</td><td>0.948</td><td>0.887</td><td>0.887</td><td>0.970</td><td>0.970</td></tr>
    <tr><td>8</td><td>22</td><td><b>0.829</b></td><td><b>0.820</b></td><td>0.703</td><td>0.703</td><td>0.924</td><td>0.924</td><td>0.853</td><td>0.853</td><td>0.980</td><td>0.980</td></tr>
    <tr><td>9</td><td>1</td><td>0.835</td><td>0.835</td><td>0.609</td><td>0.609</td><td>0.948</td><td>0.948</td><td>0.888</td><td>0.888</td><td>0.973</td><td>0.973</td></tr>
    <tr><td>9</td><td>22</td><td>0.831</td><td>0.831</td><td>0.610</td><td>0.610</td><td>0.934</td><td>0.934</td><td>0.885</td><td>0.885</td><td>0.983</td><td>0.983</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Non-overlapping bands.** The printed columns span 0.780–0.840 (PSO-DCN), 0.600–0.739
   (GWO-DCN), 0.920–0.958 (DPE-EWA-DCN), 0.850–0.909 (EFO-DCN) and 0.960–0.989 (DS-EFO-DCN). In
   197 of 197 rows the five methods rank in the same order.
2. **Repeated rows.** Subject 6, electrodes 21 and 22, are identical in all five columns to
   subject 5, electrodes 21 and 22 (0.830, 0.693, 0.931, 0.897, 0.962 and 0.824, 0.603, 0.946,
   0.891, 0.975). Subject 5's rows reproduce; subject 6's do not (see below).
3. **The quoted percentages do not follow from the printed table.** From the printed cells of
   subject 2, electrode 5 (0.833, 0.663, 0.947, 0.855, 0.960), the four ratios are 15.25%,
   44.80%, 1.37% and 12.28%, against the quoted 15.22%, 44.92%, 1.46% and 12.29%. The unrounded
   generated values give the quoted figures (see *Finding*).
4. **Printing irregularities.** 983 cells have three decimals, three have four (0.8633, 0.8029,
   0.9571), four have fewer (0.71, 0.79, 0.8, 0.8), and one reads "80.936" (subject 4,
   electrode 1, DPE-EWA-DCN). The PDF prints the same values.

## Not explained

45 of the 990 cells are not reproduced and are not claimed by `replay.py`:

- **Subject 6, electrodes 21–22 (10 cells).** They repeat subject 5's rows. The draws at these
  positions differ, while the draws around them match, so the stream continued underneath.
- **Subject 8, PSO-DCN electrodes 12–22 (11 cells) and 13 GWO-DCN cells** (electrodes 1, 3–8,
  10–13, 15, 16). The other cells of both columns reproduce at their stream positions. The
  unmatched cells lie within the methods' bands, 0.0006 to 0.009 from the generated values
  (`compare.csv`). The `rngdetect` screen of these cells finds no generator (`screen/`).
- **11 single cells.** Subject 1 GWO-DCN electrodes 13 and 15 (printed 0.663 and 0.644,
  generated 0.6616 and 0.6456); subject 2 PSO-DCN and GWO-DCN electrode 2 (0.811 vs 0.8141, 0.659
  vs 0.6538), DS-EFO-DCN electrode 14 (0.989 vs 0.9829) and GWO-DCN electrode 22 (0.618 vs
  0.6120); subject 4 DPE-EWA-DCN electrode 1, printed "80.936" (generated 0.9356, which rounds to
  0.936, the printed digits after the leading 8); subject 5 EFO-DCN electrode 10 (0.859 vs
  0.85849978, one unit off in the last digit); subject 8 EFO-DCN electrode 10 (0.869 vs 0.8679);
  subject 9 DS-EFO-DCN electrode 2 (0.987 vs 0.9850) and PSO-DCN electrode 16 (0.824 vs 0.8262).
  The paper does not explain them.
- **The 2,395 earlier draws.** Their use is unknown. The screen matched no other table; Tables
  2, 3, 5, 6 and 7 print one or two decimals, too coarse to tie to a generator.
- **Why some stretches are rounded and others truncated.**

## Open checks

- Section 5.5 quotes percentages for electrode 5 of subject 5 from Figure 6 ("16.87% better
  than PSO-DCN, 58% better than GWO-DCN, 3.19% better than DPE-EWA-DCN, and 7.77% better than
  EFO-DCN"). Table 4's printed row for that electrode gives 17.74%, 53.81%, 3.19% and 7.79%
  (`checks.py`). Whether Figure 6 is plotted from these values is not checked.
- No earlier version (thesis, preprint or conference paper) by these authors was found. A
  similar 2022 article by other authors, Devulapalli et al., *Optimized deformable convolution
  network for detection and mitigation of ocular artifacts from EEG signal* (Multimedia Tools
  and Applications), was not compared.
- Ask the authors for the per-electrode outputs behind Table 4.

## Technical notes

- `np.random.RandomState(5489).random_sample()` produces the same doubles as MATLAB's `rand` in
  a fresh session (53-bit doubles from two 32-bit Mersenne Twister outputs). `replay.m` loads that
  state from `mt19937_seed5489_state.txt` in Octave and calls `rng('default')` in MATLAB.
- The screen reported Table 4 as 24 separate blocks (508 claimed values). Their stream positions
  agree with the single program above for every value but one: the screen also assigned the cell
  for subject 6, electrode 1, EFO-DCN (0.880) to position 2,813, just after subject 4's EFO-DCN
  block. In the single program that cell is position 3,011, which also reproduces it. Blocks
  F1B4, F1B13 and F1B24 use maps the screen fitted to their mix of rounded and truncated cells
  (e.g. `0.77943 + 0.06011 * u`); the bands above reproduce the same cells.
- Cells printed with fewer than three decimals are compared as 0.710, 0.790 and 0.800.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'EFO-DCN [11]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2814)` | `rng('default')`, then `0.85 + 0.06 * rand(2814, 1)` | 2791–2813 | 23 of 23 |
| F1B2 | Table 4, column 'GWO-DCN [7]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2769)` | `rng('default')`, then `0.6 + 0.14 * rand(2769, 1)` | 2747–2768 | 22 of 22 |
| F1B3 | Table 4, column 'PSO-DCN [8]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2417)` | `rng('default')`, then `0.78 + 0.06 * rand(2417, 1)` | 2395–2416 | 22 of 22 |
| F1B4 | Table 4, column 'PSO-DCN [8]' | `np.random.seed(5489)`, then `0.77943 + 0.06011 * np.random.random_sample(2637)` | `rng('default')`, then `0.77943 + 0.06011 * rand(2637, 1)` | 2615–2636 | 22 of 22 |
| F1B5 | Table 4, column 'PSO-DCN [8]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(2857)` | `rng('default')`, then `0.78 + 0.06 * rand(2857, 1)` | 2835–2856 | 22 of 22 |
| F1B6 | Table 4, column 'PSO-DCN [8]' | `np.random.seed(5489)`, then `0.78 + 0.06 * np.random.random_sample(3077)` | `rng('default')`, then `0.78 + 0.06 * rand(3077, 1)` | 3055–3076 | 22 of 22 |
| F1B7 | Table 4, column 'GWO-DCN [7]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2879)` | `rng('default')`, then `0.6 + 0.14 * rand(2879, 1)` | 2857–2878 | 22 of 22 |
| F1B8 | Table 4, column 'GWO-DCN [7]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(3099)` | `rng('default')`, then `0.6 + 0.14 * rand(3099, 1)` | 3077–3098 | 22 of 22 |
| F1B9 | Table 4, column 'DPE-EWA-DCN [38]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2461)` | `rng('default')`, then `0.92 + 0.038 * rand(2461, 1)` | 2439–2460 | 22 of 22 |
| F1B10 | Table 4, column 'DPE-EWA-DCN [38]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2681)` | `rng('default')`, then `0.92 + 0.038 * rand(2681, 1)` | 2659–2680 | 22 of 22 |
| F1B11 | Table 4, column 'DPE-EWA-DCN [38]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(2901)` | `rng('default')`, then `0.92 + 0.038 * rand(2901, 1)` | 2879–2900 | 22 of 22 |
| F1B12 | Table 4, column 'DPE-EWA-DCN [38]' | `np.random.seed(5489)`, then `0.92 + 0.038 * np.random.random_sample(3121)` | `rng('default')`, then `0.92 + 0.038 * rand(3121, 1)` | 3099–3120 | 22 of 22 |
| F1B13 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.9596 + 0.0288 * np.random.random_sample(2505)` | `rng('default')`, then `0.9596 + 0.0288 * rand(2505, 1)` | 2483–2504 | 22 of 22 |
| F1B14 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2725)` | `rng('default')`, then `0.96 + 0.029 * rand(2725, 1)` | 2703–2724 | 22 of 22 |
| F1B15 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2945)` | `rng('default')`, then `0.96 + 0.029 * rand(2945, 1)` | 2923–2944 | 22 of 22 |
| F1B16 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3165)` | `rng('default')`, then `0.96 + 0.029 * rand(3165, 1)` | 3143–3164 | 22 of 22 |
| F1B17 | Table 4, column 'EFO-DCN [11]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(2593)` | `rng('default')`, then `0.85 + 0.06 * rand(2593, 1)` | 2571–2592 | 22 of 22 |
| F1B18 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2835)` | `rng('default')`, then `0.96 + 0.029 * rand(2835, 1)` | 2813–2834 | 22 of 22 |
| F1B19 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3275)` | `rng('default')`, then `0.96 + 0.029 * rand(3275, 1)` | 3253–3274 | 22 of 22 |
| F1B20 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(2615)` | `rng('default')`, then `0.96 + 0.029 * rand(2615, 1)` | 2593–2614 | 21 of 21 |
| F1B21 | Table 4, column 'EFO-DCN [11]' | `np.random.seed(5489)`, then `0.85 + 0.06 * np.random.random_sample(3031)` | `rng('default')`, then `0.85 + 0.06 * rand(3031, 1)` | 3011–3030 | 20 of 20 |
| F1B22 | Table 4, column 'DS-EFO-DCN' | `np.random.seed(5489)`, then `0.96 + 0.029 * np.random.random_sample(3053)` | `rng('default')`, then `0.96 + 0.029 * rand(3053, 1)` | 3033–3052 | 20 of 20 |
| F1B23 | Table 4, column 'GWO-DCN [7]' | `np.random.seed(5489)`, then `0.6 + 0.14 * np.random.random_sample(2659)` | `rng('default')`, then `0.6 + 0.14 * rand(2659, 1)` | 2643–2658 | 16 of 16 |
| F1B24 | Table 4, column 'GWO-DCN [7]' | `np.random.seed(5489)`, then `0.59982 + 0.13964 * np.random.random_sample(2429)` | `rng('default')`, then `0.59982 + 0.13964 * rand(2429, 1)` | 2417–2428 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table4.csv` | Table 4 as printed (subject, electrode, five methods), transcribed from the article XML |
| `replay.py` | regenerates Table 4 and the Section 5.6 percentages with NumPy and compares every cell; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave, and the seed-5489 state Octave loads |
| `checks.py` | checks that need no generator: precision, bands, repeated rows, the quoted percentages |
| `compare.csv` | per cell: published, generated (exact) and diff (published − generated), written by `replay.py` |
| `screen/` | `rngdetect` screen of the unmatched subject 8 cells (input CSV and result: no hit) |
| `requirements.txt` | `numpy` |
| `sources/` | the article PDF for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
