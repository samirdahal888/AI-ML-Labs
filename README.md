# AI-ML-Labs

Hands-on machine learning notebooks for students.

## Labs

- **Linear-Regression/** – predict a student's placement package from their CGPA (`placement.csv` included).

## Setup

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/):

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Clone the repo and install everything:

   ```bash
   git clone <repo-url>
   cd AI-ML-Labs
   uv sync
   ```

That's it. Now open a notebook and run it.
