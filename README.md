# A/B Testing ReAct vs. Reflexion — Lab Starter
Repository: https://github.com/Lara-LM-SME/lab-ab-test-react-vs-reflexion

**Files**
- `agent_ab_test.ipynb` — the notebook learners complete.
- `benchmark/travel_tasks.json` — small, reproducible task set.
- `agents/react_agent.py` — fast, greedy "ReAct-like" baseline.
- `agents/reflexion_agent.py` — one-pass repair "Reflexion-like" agent.
- `utils/engine.py` — shared planning/evaluation helpers.
- `run_benchmark.py` — optional CLI runner.
- `requirements.txt` — minimal deps (notebook usually preconfigured).

**Quick Start**
1. Open `agent_ab_test.ipynb`.
2. Run **Part 1** to benchmark ReAct.
3. Run **Part 2** to benchmark Reflexion.
4. Complete **Part 3**: fill the table, write analysis and recommendation.
5. Submit the notebook with visible outputs.

**What counts as "success"?**
- All `must_include` tags covered at least once in the plan
- No `avoid` tags used
- Avg cost per day ≤ `max_budget_per_day`

This is an **offline, no-API** simulation for timing & success comparisons. Reflexion takes a repair pass when needed, so it tends to be **slower but more robust** than ReAct on this toy benchmark.


### One-time setup (VS Code + WSL + venv)

Follow these steps should you wish to run this locally outside of the lab.

```bash
# In WSL, open the project root
cd ab_test_react_vs_reflexion_lab

# Create & activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# (Recommended) Register this venv as a Jupyter kernel
python -m ipykernel install --user --name abtest-react-reflexion