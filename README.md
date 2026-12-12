# Equity Duration and the Transmission of ECB Monetary Policy

Code, paper and slides for a working paper on how firm-level equity duration shapes the response of euro-area stock prices to ECB monetary policy surprises. The project grew out of an MSc thesis at the University of Mannheim; the thesis version of the code is archived in a separate repository.

## Repository structure

```
code/         notebooks and shared Python modules (data pulls, duration estimation, regressions)
paper/        LaTeX source of the paper (paper.tex, sections/, references.bib)
slides/       Beamer deck (paper_deck.tex) and slide-specific figures
literature/   reading notes (PDFs are not versioned)
data/         data root, not versioned (see "Data")
```

`paper/graphs` and `paper/tables` are symlinks to `data/graphs` and `data/tables`, which the notebooks write. The paper and the slides therefore compile only after the pipeline has been run locally.

## Pipeline

Run the notebooks in `code/` in this order; each stage consumes the outputs of the previous one.

1. **Universe and returns**
   - `Euro500_Portfolio.ipynb`: quarterly Euro 500 constituents (500 largest euro-area firms).
   - `LSEG_DataPull_DailyReturns.ipynb`: daily firm returns. Writes the raw pull to `euro500_daily_returns.parquet`.
   - `Euro500_IndexReturns.ipynb`: index return, betas, abnormal returns. Adds these to `euro500_daily_returns.parquet`; it has to run after every new return pull and before the regressions.
2. **Fundamentals**
   - `LSEG_DataPull_Netpayout.ipynb`: balance-sheet, income and payout items.
3. **Equity duration**
   - `EQDuration_NetPayout.ipynb`: net payout duration, the only duration measure of the paper. Structure of Gonçalves (2021) with an anchored long-run growth rate, a firm-specific long-run payout level and profitability from net income; `DURATION_MODEL = "goncalves"` gives the plain replication.
4. **Regressions**
   - `ECBShocks_Equities_Regressions.ipynb`: firm-level regressions on ECB announcements (controls free per announcement, policy-minus-information difference, permutation inference), local projections, placebo tests, robustness, and the ordinary-day analysis on Bund-yield changes.
   - `ECBShocks_Index_Regressions.ipynb`: response of the index to the two shocks and its relation to the value-weighted duration of the index.

Shared modules: `project_paths.py` (data root; override with `PROJECT_DATA_DIR`), `lseg_series_puller.py` (LSEG pull engine with caching), `plot_style.py` (figure style).

## Environment

Python 3.13.

```bash
cd code
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The LSEG pull notebooks need a valid `lseg-data` configuration and credentials, which are not part of this repository.

## Data

`data/` sits next to `code/` and is not versioned:

```
data/intermediate/   parquet outputs of the pipeline and external inputs
data/cache/          per-firm LSEG pull caches
data/graphs/         figures, by notebook
data/tables/         regression tables, by notebook
```

External inputs expected in `data/intermediate/`:

- `shocks_ecb_mpd_me_d.csv`: ECB monetary policy and central bank information shocks, from Marek Jarociński's [`jkshocks_update_ecb`](https://github.com/marekjarocinski/jkshocks_update_ecb).
- `Dataset_EA-MPD.xlsx`: Euro Area Monetary Policy Event-Study Database (Altavilla et al. 2019), from the ECB website.
- `rates_2yOIS_daily.parquet`: daily euro-area 2-year OIS rate.
- `stoxx600_membership_matrix_1999_2025_eurohq.parquet`: STOXX 600 membership, used for benchmark comparison plots only.

Raw LSEG/Refinitiv data is proprietary and cannot be redistributed; the `data/` tree has to be recreated with your own LSEG entitlement.

## License

Code is released under the MIT License (see `LICENSE`). Market data from LSEG/Refinitiv and the ECB EA-MPD are subject to their providers' terms.
