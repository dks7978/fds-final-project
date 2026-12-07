# FDS Final Project: Taking Advice from ChatGPT

Foundations of Data Science, Fall 2026

Group: Simran Bardhan, Daanvir Singh, Swastik Karwa

Screencast: https://drive.google.com/drive/folders/1sKejrbm62nUw0PuNc9whk_guw5neI1lX

## Question

Does correct rather than incorrect ChatGPT advice change the probability that a student moves toward the advice, after adjusting for question topic?

## Results

| Model | Effect of correct advice (percentage points) | 89% HDI | Pr(effect > 0) |
|---|---|---|---|
| Adjusted for topic | 4.1 | 1.2 to 7.2 | 0.99 |
| Unadjusted | 1.9 | -1.2 to 4.9 | 0.84 |

The causal interpretation holds only under the assumptions of the DAG; see the limitations in the notebook.

## Files

- `FDS_Final_Project.ipynb`: executed notebook with the full analysis, ending with the group member contributions (Section 10)
- `FDS_Final_Project.pdf`: PDF write-up of the same run. Pages 1-19 are the report and page 20 has the screencast link
- `data/analysis_data.csv`: 2,828 real responses (participant number, topic, advice correctness, weight on advice)
- `fetch_data.py`: downloads the original study file and checks the analysis data against it
- `requirements.txt`: pinned packages
- `proposal.pdf`: submitted proposal

## Run it (Windows PowerShell, Python 3.11 or 3.12)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab FDS_Final_Project.ipynb
```

Then choose **Run > Restart Kernel and Run All Cells**. It takes about two minutes. No C++ compiler is needed because sampling uses `nutpie`; warnings about `g++` can be ignored.

On macOS or Linux, use `.venv/bin/python` in place of `.\.venv\Scripts\python.exe`.

## Data source

Peter Zhang (2023), *Taking Advice from ChatGPT*: https://github.com/petezh/ChatGPT-Advice and https://arxiv.org/abs/2305.11888
