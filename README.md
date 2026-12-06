# FDS Final Project — Taking Advice from ChatGPT

NYU Tandon, Foundations of Data Science, Fall 2026

Group: Simran Bardhan, Daanvir Singh, Swastik Karwa

## Research question
Does correct rather than incorrect GPT advice change the probability of moving toward the advice, after adjusting for MMLU topic? The analysis follows the submitted proposal (included as `proposal.pdf`).

## Files
- `FDS_Final_Project.ipynb`: executed Jupyter notebook with code, plots, diagnostics and conclusions.
- `FDS_Final_Project.pdf`: PDF export of the same executed notebook.
- `data/analysis_data.csv`: all 2,828 real observations projected to participant index, topic, binary treatment and binary outcome. No imputation or synthetic observations in the empirical fit.
- `fetch_data.py`: downloads and validates the original source file and verifies the supplied analysis CSV against it.
- `requirements.txt`: compatible intended PyMC environment (Python 3.11 recommended).
- `proposal.pdf`: originally submitted proposal.

## Reproduce with PyMC (recommended before submission)
Run from the repository root. Use Python 3.11 (or 3.12) rather than the system Python 3.13.

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python fetch_data.py
FDS_BACKEND=pymc python -m jupyter nbconvert --to notebook --execute --inplace FDS_Final_Project.ipynb --ExecutePreprocessor.timeout=1800
python -m jupyter nbconvert --to html FDS_Final_Project.ipynb
```

Open the resulting HTML in a browser and print to PDF, or, if a full TeX distribution (including xelatex and bibtex) is installed, run:

```bash
python -m jupyter nbconvert --to pdf FDS_Final_Project.ipynb
```

Inspect the new MCMC diagnostics and compare results to the precomputed numerical fit. For PyMC, check R-hat <= 1.01, adequate effective sample sizes and zero divergences. The delivered notebook was executed with the documented numerical-integration backend because the authoring runtime's ArviZ and PyMC packages were incompatible. This backend uses the identical priors and likelihood; the reported results are actual numerical posterior estimates. No PyMC NUTS run or MCMC diagnostics were fabricated. To reproduce the delivered execution with compatible base scientific Python packages, use `FDS_BACKEND=grid` instead. The pinned PyMC environment was not installed or tested in the authoring runtime. Use the PyMC route to meet the proposal's sampling commitment.

## Data provenance
Source: Peter Zhang (2023), *Taking Advice from ChatGPT*, https://github.com/petezh/ChatGPT-Advice and https://arxiv.org/abs/2305.11888.
Original CSV: https://github.com/petezh/ChatGPT-Advice/blob/main/data/cleaned_responses/responses_0425_features.csv
Original Git blob SHA: `ec37e492992575f3d793ee5c8829f5d696e621dc`.
The original CSV is public upstream but is not bundled here; use the fetch script to obtain it locally. The compact analysis file was extracted from the exact source GitHub blob, preserving every participant's topic/treatment/outcome observations. The dataset is sorted by pseudonymous participant index and original within-participant order. The original source includes additional free-text and identifiers unnecessary for this analysis; keep it out of version control. The notebook only needs the included analysis CSV.

## Main results from the included executed notebook
- Observed move rate: 58.28% incorrect advice; 60.27% correct advice.
- Topic-adjusted posterior median risk difference: +4.61 percentage points; 95% equal-tailed credible interval approximately +1.14 to +8.57 pp.
- Topic-adjusted posterior median OR: 1.22; 95% CrI 1.05–1.46.
- Participant-clustered frequentist sensitivity interval for log odds: 0.011–0.346.

Causal interpretation requires conditional exchangeability and the other assumptions explained in the notebook. Do not claim that correctness was randomized or that topic adjustment proves causation.

## Submission checklist
1. Review the code and results with all group members and confirm course rules on AI-assisted work and the final-project rubric.
2. Preferably rerun with PyMC and regenerate the PDF so both artifacts match. Check diagnostics, plots and conclusions.
3. Upload the notebook and the included analysis CSV for the notebook/data assignment, following the portal's file-format rules; optionally include the upstream original CSV if required.
4. Upload the matching notebook PDF separately to the PDF assignment.
5. A GitHub repository is supplementary unless explicitly required; use a private repo and add teammates as collaborators.
