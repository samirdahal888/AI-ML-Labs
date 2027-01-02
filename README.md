# AI-ML-Labs

Hands-on machine learning notebooks for students. Work through the labs in order.

## Labs

| # | Folder | Notebooks | What you learn | Data |
|---|---|---|---|---|
| 01 | `01-Linear-Regression/` | `Simple-Linear-Regression.ipynb` | Predict a student's placement package from their CGPA | `placement.csv` |
| | | `01-Linear-Regression.ipynb` | Predict house prices with linear regression | `Housing_data.txt`, `USA_Housing.csv`, `data.csv` |
| 02 | `02-Nonlinear-Regression-and-Overfitting/` | `02-Nonlinear-Regression-and-Overfitting.ipynb` | Fit curves with polynomial regression and see what overfitting looks like | `MonthlySales_data.csv`, `USA_Housing.csv` |
| 03 | `03-Logistic-Regression/` | `Logistic_Regression_Simple.ipynb` | Classify tumours as malignant or not, the quick version | Built into scikit-learn |
| | | `Week_1_Day_2_Logistic_Regression.ipynb` | The same problem in depth: sigmoid, training, prediction | Built into scikit-learn |
| 04 | `04-K-Means-Clustering/` | `k-means-clustering.ipynb` | Group mall customers and countries into clusters | `Mall_Customers.csv`, `Country-data.csv` |
| 05 | [`05-Model-Deployment/`](05-Model-Deployment/README.md) | `Titanic-Model-Training.ipynb` | Train a model, build an API and a web page for it, and host them online | `titanic.csv` |

All data files are in the repo. You don't need to download anything else.

---

## Setup (one time, about 5 minutes)

You need two tools: **Git** (to download the repo) and **uv** (to install Python and the libraries).
You do **not** need to install Python yourself. uv installs the right version (3.12) for you.

### Step 1: Install Git

Check whether you already have it. Open a terminal (Windows: **PowerShell**; macOS: **Terminal**) and run:

```bash
git --version
```

If you see a version number, skip to Step 2. If not:

- **Windows:** download and install from <https://git-scm.com/download/win> (the default options are fine).
- **macOS:** run `xcode-select --install`, or install from <https://git-scm.com/download/mac>.
- **Linux (Ubuntu/Debian):** `sudo apt install git`

### Step 2: Install uv

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Close the terminal and open a new one**, then check that it worked:

```bash
uv --version
```

If you get "command not found" or "not recognized", see [Troubleshooting](#troubleshooting).

### Step 3: Download the labs

```bash
git clone https://github.com/samirdahal888/AI-ML-Labs.git
cd AI-ML-Labs
```

### Step 4: Install everything

```bash
uv sync
```

This downloads Python 3.12 if needed and installs the exact library versions the labs were tested with
(numpy, pandas, matplotlib, seaborn, scikit-learn, Jupyter) into a `.venv` folder inside the project.
It does not change anything else on your computer.

---

## Running the notebooks

Pick **one** of these two options.

### Option A: Jupyter in the browser (simplest)

From inside the `AI-ML-Labs` folder:

```bash
uv run jupyter lab
```

Your browser opens. Go into a lab folder (for example `01-Linear-Regression`), open a notebook, and run the cells
one by one with **Shift + Enter**. To stop Jupyter, press **Ctrl + C** in the terminal.

### Option B: VS Code

1. Install [VS Code](https://code.visualstudio.com/) and its **Python** and **Jupyter** extensions.
2. Open the `AI-ML-Labs` folder in VS Code (**File → Open Folder**).
3. Open a notebook, click **Select Kernel** (top right) → **Python Environments** → choose the one that shows `.venv`.
4. Run the cells with **Shift + Enter**.

---

## Getting new labs

When new labs are added, update your copy from inside the `AI-ML-Labs` folder:

```bash
git pull
uv sync
```

If `git pull` complains about your local changes, save your own work as a copy first
(for example `my-notes.ipynb`), or run `git stash` before pulling.

---

## Troubleshooting

**`uv: command not found` / `uv is not recognized`**
Close **every** terminal window and open a new one. If it still fails:
- Windows: sign out and back in, or restart the computer.
- macOS / Linux: run `source $HOME/.local/bin/env`, or add `$HOME/.local/bin` to your PATH.

**`ModuleNotFoundError: No module named 'sklearn'` (or pandas, seaborn, …)**
The notebook is using the wrong Python. In Jupyter, make sure you started it with `uv run jupyter lab`
(not plain `jupyter lab`). In VS Code, select the `.venv` kernel (see Option B, step 3).
Run `uv sync` once more to make sure everything is installed.

**`FileNotFoundError: ... .csv`**
Each notebook reads its data from its own folder. Open the notebook from inside its lab folder
and don't move the CSV files out of it.

**Windows PowerShell says "running scripts is disabled"**
Use the exact uv install command above (it includes `-ExecutionPolicy ByPass`).

**Something is badly broken**
Delete the `.venv` folder inside `AI-ML-Labs` and run `uv sync` again. That rebuilds the environment from scratch.

---

## For instructors: adding a library

```bash
uv add <package-name>
```

This updates `pyproject.toml` and `uv.lock`. Commit both files so students get the same versions with `uv sync`.
