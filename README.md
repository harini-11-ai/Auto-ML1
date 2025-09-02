# AutoML Phase 1 — Starter (Step 1: Upload + Preview)

This starter gives you a working **Streamlit** app where you can upload a CSV and see:
- Head (first 5 rows)
- Shape (rows × columns)
- Missing value counts
- Dtypes (column types)
- Basic stats for numeric columns

We'll build on top of this in baby steps (preprocessing, model training, evaluation).

## How to run

```bash
# 1) Create and activate a virtual environment (recommended)
#    On Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1

#    On macOS/Linux:
python3 -m venv .venv
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
streamlit run app.py
```

Open the URL Streamlit prints (usually http://localhost:8501).

## Next steps (we'll add these together)
- Preprocessing block (missing values, encoding, split)
- Model engine (fit a few models + pick best)
- Metrics & visualizations
- Simple UI polish
