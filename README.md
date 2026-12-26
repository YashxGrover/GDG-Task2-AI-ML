# Titanic EDA — AI/ML Foundation Task 2

An exploratory data analysis project using NumPy, Pandas, Matplotlib and Seaborn. The Jupyter notebook contains the seven assignment sections, graphs and written findings. The Python implementation reproduces the same workflow without Jupyter.

## Setup

From this project folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```sh
python main.py
```

The default source is the [Titanic CSV](https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv). To use a downloaded CSV instead:

```sh
python main.py --csv /path/to/titanic.csv
```

Use `--show` to display charts interactively. Otherwise, the seven PNG charts and observations are saved to `outputs/`.

To open the official submission notebook, run `python -m notebook` and open `AIML_Task_2_Titanic_EDA.ipynb`. Restart the kernel and run all cells before submitting.

## Structure

| Module | Purpose |
|---|---|
| `src/part01_load.py` | Load and explore the data |
| `src/part02_inspect.py` | Missing data and duplicates |
| `src/part03_clean.py` | Clean the dataset |
| `src/part04_stats.py` | Descriptive statistics |
| `src/part05_visualize.py` | Five visualizations |
| `src/part06_correlation.py` | Correlation matrix and heatmap |
| `src/part07_observations.py` | Five evidence-based observations |
| `main.py` | Execute all seven modules in order |

The CSV is loaded only once. Each module receives the data or statistics it needs as function arguments; the original DataFrame is preserved. Each module imports its own dependencies, which Python caches during a run.

## Interpretation

Missing ages are estimated using medians grouped by passenger class and sex. Embarked is filled using its mode. HasCabin indicates whether cabin information is recorded. Correlation does not imply causation.

## Test

```sh
python -m unittest discover -s tests
```

The test uses synthetic data to verify the pipeline without an internet connection.
