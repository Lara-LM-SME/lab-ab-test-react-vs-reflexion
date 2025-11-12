from utils.engine import greedy_plan, evaluate_plan

def run(task, catalog):
    # 1) Make an initial plan (same greedy base as ReAct)
    plan, cost = greedy_plan(task, catalog)

    # 2) "Reflexion": if failed, try a simple repair pass
    if not evaluate_plan(task, plan, cost):
        must = set(task.get("must_include", []))
        avoid = set(task.get("avoid", []))
        # Identify which tags are missing
        present = set()
        for act in plan:
            present.update(act["tags"])

        missing = list(must - present)

        # Try to replace items to cover missing tags while respecting avoid
        for need in missing:
            # find candidate with needed tag not in plan and not avoided
            candidate = None
            for act in catalog[task["city"]]:
                if need in act["tags"] and avoid.isdisjoint(act["tags"]) and act not in plan:
                    candidate = act
                    break
            if candidate is None:
                continue
            # replace the last non-required activity if possible
            if plan:
                replaced = plan.pop()  # naive swap
                cost -= replaced["cost"]
            plan.append(candidate)
            cost += candidate["cost"]

        # One repair pass only (keeps it slower than ReAct but still quick)
    return plan, cost
