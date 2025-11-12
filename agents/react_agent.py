from utils.engine import greedy_plan

def run(task, catalog):
    # Single-pass greedy planning (fast, may miss constraints).
    return greedy_plan(task, catalog)
