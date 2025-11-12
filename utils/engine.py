import time
from collections import defaultdict

# Simple catalog of activities per city.
# Each activity has tags and a nominal cost.
CATALOG = {
    "Paris": [
        {"name": "Louvre Museum", "tags": ["museum", "history"], "cost": 45},
        {"name": "Eiffel Tower View", "tags": ["viewpoint"], "cost": 35},
        {"name": "Seine Food Market", "tags": ["food"], "cost": 25},
        {"name": "Lux Shopping Avenue", "tags": ["luxury"], "cost": 80},
        {"name": "Night Seine Cruise", "tags": ["nightlife"], "cost": 55},
        {"name": "Jardin du Luxembourg", "tags": ["park", "kid_friendly"], "cost": 10},
    ],
    "London": [
        {"name": "British Museum", "tags": ["museum", "history"], "cost": 0},
        {"name": "Hyde Park Stroll", "tags": ["park", "kid_friendly"], "cost": 0},
        {"name": "Borough Food Market", "tags": ["food"], "cost": 20},
        {"name": "Soho Night Out", "tags": ["nightlife"], "cost": 60},
        {"name": "Mayfair Boutiques", "tags": ["luxury"], "cost": 120},
        {"name": "Thames View Walk", "tags": ["viewpoint"], "cost": 0},
    ],
    "Rome": [
        {"name": "Colosseum Tour", "tags": ["history"], "cost": 30},
        {"name": "Vatican Museums", "tags": ["museum", "history"], "cost": 25},
        {"name": "Trastevere Food Crawl", "tags": ["food"], "cost": 30},
        {"name": "Villa Borghese Park", "tags": ["park", "kid_friendly"], "cost": 10},
        {"name": "Luxury Via Condotti", "tags": ["luxury"], "cost": 100},
        {"name": "Tiber Nightlife", "tags": ["nightlife"], "cost": 50},
    ],
    "Tokyo": [
        {"name": "Akihabara Tech Walk", "tags": ["tech"], "cost": 20},
        {"name": "Asakusa Temple History", "tags": ["history"], "cost": 10},
        {"name": "Tsukiji Food Street", "tags": ["food"], "cost": 25},
        {"name": "Ueno Park", "tags": ["park", "kid_friendly"], "cost": 0},
        {"name": "Ginza Luxury", "tags": ["luxury"], "cost": 150},
        {"name": "Shibuya Nightlife", "tags": ["nightlife"], "cost": 70},
    ],
}

def greedy_plan(task, catalog=CATALOG):
    """
    Greedy "ReAct-like" planner: pick activities that cover must-have tags first,
    then fill days with any non-avoided activities. No self-correction.
    Returns (plan, total_cost).
    """
    city = task["city"]
    days = task["days"]
    must = set(task.get("must_include", []))
    avoid = set(task.get("avoid", []))

    choices = [a for a in catalog[city] if avoid.isdisjoint(a["tags"])]
    plan = []
    covered = set()
    total_cost = 0

    # First cover must-have tags
    for tag in list(must):
        for act in choices:
            if tag in act["tags"] and act not in plan:
                plan.append(act)
                total_cost += act["cost"]
                covered.update(act["tags"])
                break

    # Fill remaining slots (assume 2 activities/day for simplicity)
    needed = max(0, days * 2 - len(plan))
    for act in choices:
        if needed == 0:
            break
        if act not in plan:
            plan.append(act)
            total_cost += act["cost"]
            covered.update(act["tags"])
            needed -= 1

    return plan, total_cost

def evaluate_plan(task, plan, total_cost):
    """
    Success if:
    - All must_include tags appear at least once in the plan's activities.
    - No avoided tags appear.
    - Average cost per day <= max_budget_per_day.
    """
    days = task["days"]
    must = set(task.get("must_include", []))
    avoid = set(task.get("avoid", []))
    budget = task.get("max_budget_per_day", 99999)

    present = set()
    for act in plan:
        present.update(act["tags"])
        if not avoid.isdisjoint(act["tags"]):
            return False  # violated avoidance

    if not must.issubset(present):
        return False

    avg_per_day = total_cost / max(1, days)
    if avg_per_day > budget:
        return False

    return True

def run_benchmark(agent_fn, tasks, catalog=CATALOG):
    latencies = []
    successes = 0
    raw = []

    for t in tasks:
        t0 = time.perf_counter()
        plan, cost = agent_fn(t, catalog)
        ok = evaluate_plan(t, plan, cost)
        dt_ms = (time.perf_counter() - t0) * 1000.0
        latencies.append(dt_ms)
        successes += int(ok)
        raw.append({
            "task_id": t["id"],
            "success": bool(ok),
            "latency_ms": dt_ms,
            "avg_cost_per_day": cost / max(1, t["days"]),
        })

    success_rate = successes / max(1, len(tasks))
    avg_latency_ms = sum(latencies) / max(1, len(latencies))
    return success_rate, avg_latency_ms, raw
