# CSV Profiler

Generate a profiling report for a CSV file from two Interface.

## Features

* **Dual Interface**:
    * **CLI**: Fast and scriptable. Generates JSON and Markdown reports.
    * **GUI (Streamlit)**: Interactive drag-and-drop interface for easy analysis.

## Requirments
    Python 3.11+
    uv package manager
    Streamlit    

## Setup
    uv venv -p 3.11
    uv pip install -r requirements.txt


## Run CLI

```bash
# If you have a src/ folder:
#   Mac/Linux: export PYTHONPATH=src
#   Windows:   $env:PYTHONPATH="src"
```

```bash
uv run python -m csv_profiler.cli profile data/sample.csv --out-dir outputs
```

Or:

```bash
PYTHONPATH=src uv run python -m csv_profiler.cli data/sample.csv
```

> Sometime an error happen to me (**moudel not found** → I move to the root
> (`csv-profiler`) then run the command) above

## Note 
 I chnaged the app.py place from src/csv_profiler/app.py --to--> src/app.py
    so when run app.py (uv run streamlit run app.py) move to it directory (src)


## Run GUI

```bash
# If you have a src/ folder:
#   Mac/Linux: export PYTHONPATH=src
#   Windows:   $env:PYTHONPATH="src"

uv run streamlit run app.py
```


## Screenshot
![Streamlit Interface Example](assets/pic.png)

## Output
* **CLI Execution:**
  * `outputs/report.json`
  * `outputs/report.md`

* **Streamlit Execution:**
  * `report.json` / `report.md` (Current working directory)
  * `outputs/report.json` / `outputs/report.md`


